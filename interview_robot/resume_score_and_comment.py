from langchain_community.document_loaders import PyPDFLoader
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from pydantic import BaseModel, Field
import os
import pdfplumber
import numpy as np
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables import RunnableWithMessageHistory
from langchain_community.chat_message_histories import SQLChatMessageHistory
from rapidocr_onnxruntime import RapidOCR
def get_session_history(session_id:str):
    """从内存中的历史消息列表中 返回历史聊天消息"""
    return SQLChatMessageHistory(
        session_id=session_id,
        connection='sqlite:///chat_history.db'
    )
def load_pdf(file_path):
    # 1. 规范化路径处理 
    clean_path = os.path.normpath(file_path.strip().strip('"').strip("'"))
    
    if not os.path.exists(clean_path):
        print(f"❌ 路径不存在: {clean_path}")
        return None
    
    full_text = ""
    try:
        # 2. 首先尝试使用 pdfplumber 提取文本层
        with pdfplumber.open(clean_path) as pdf:
            text_list = []
            for page in pdf.pages:
                t = page.extract_text()
                if t:
                    text_list.append(t)
            full_text = "\n\n".join(text_list)
        
        # 3. 如果文本层为空（可能是扫描件），则启动 OCR
        if len(full_text.strip()) < 10:
            print("🔍 检测到纯图片或空内容，正在启动 OCR 识别...")
            engine = RapidOCR()
            ocr_text_list = []
            
            with pdfplumber.open(clean_path) as pdf:
                for page in pdf.pages:
                    # 将 PDF 页面转换为图片（通过 pdfplumber 的 page_image）
                    img_pil = page.to_image(resolution=200).original
                    img_np = np.array(img_pil)
                    result, _ = engine(img_np)
                    if result:
                        # 拼接 OCR 识别出的每一行文字
                        page_ocr_text = " ".join([line[1] for line in result])
                        ocr_text_list.append(page_ocr_text)
            
            full_text = "\n\n".join(ocr_text_list)
            
        print(f"--- 调试：路径 {clean_path} ---")
        print(f"--- 调试：成功提取字符数: {len(full_text)} ---")
        return full_text
        
    except Exception as e:
        print(f"❌ 读取PDF过程中发生致命错误: {e}")
        return None

class resume_Output(BaseModel):
    education_score: int = Field(description="学历背景评分(0-100)：重点看专业相关性和学校档次")
    experience_score: int = Field(description="工作/项目经历评分(0-100)：重点看与岗位的匹配度")
    skill_score: int = Field(description="技术栈匹配度评分(0-100)：核心技能是否掌握")
    final_score: int = Field(description="根据以上三项加权计算的最终得分(0-100)")
    reasoning: str = Field(description="给出这个分数的具体理由，犀利一点")
    comment: str = Field(description="给候选人的简短建议")
    
def resume_score_and_comment(file_path,post,llm,session_id):
    doc_content = load_pdf(file_path)
    if not doc_content or len(doc_content) < 50:
        print("警告：PDF内容似乎为空或读取失败，模型可能在‘幻觉’打分。")
        # 始终返回结构一致的字典，避免调用方按字段取值时报错
        return {
            "education_score": 0,
            "experience_score": 0,
            "skill_score": 0,
            "final_score": 0,
            "reasoning": "无法读取简历内容，未能进行有效分析。",
            "comment": "请检查简历 PDF 是否可正常打开，或尝试上传文本版简历。"
        }

    resume_parser = JsonOutputParser(pydantic_object=resume_Output)
    resume_format_instruction = resume_parser.get_format_instructions()

    # 修复点 1: 建议改为 from_messages 模式以更好地支持历史记录
    analysis_prompt = ChatPromptTemplate.from_messages([
        ("system", "你是一个极其严格的资深技术面试官..."),
        MessagesPlaceholder(variable_name="chat_history"),
        ("user", "岗位：{post}\n简历内容：{doc_content}\n格式要求：{resume_format_instruction}")
    ])

    input_data = {
        "doc_content": doc_content,
        "post": post,
        "resume_format_instruction": resume_format_instruction
    }

    chain = analysis_prompt | llm 
    
    chain_with_message_history = RunnableWithMessageHistory(
        chain,
        get_session_history,
        input_messages_key='doc_content', 
        history_messages_key='chat_history'
    )
    
    # 获取原始输出
    ai_message = chain_with_message_history.invoke(
        input_data,
        config={"configurable": {"session_id": session_id}}
    )

    # 再次解析，统一返回字典结构
    parsed = resume_parser.invoke(ai_message)
    if isinstance(parsed, dict):
        return parsed
    if hasattr(parsed, "model_dump"):
        return parsed.model_dump()
    return dict(parsed)