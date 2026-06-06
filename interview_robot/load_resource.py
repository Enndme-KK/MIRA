import os
from transformers import AutoModelForCausalLM, AutoTokenizer
from transformers import pipeline
from langchain_community.llms import HuggingFacePipeline
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
import torch
from langchain_openai import ChatOpenAI
import dotenv
dotenv.load_dotenv(".env")
API_KEY = os.getenv("SILICONFLOW_API_KEY") or os.getenv("PING_API_KEY")
BASE_URL = os.getenv("SILICONFLOW_BASE_URL") or os.getenv("PING_BASE_URL") or "https://api.siliconflow.cn/v1"
MODEL = os.getenv("SILICONFLOW_MODEL") or "deepseek-ai/DeepSeek-V3.2"


# MODEL_PATH = "./model/shizelei/emotional_interview_robot" 

# if not os.path.exists(os.path.join(MODEL_PATH, "config.json")):
#     raise FileNotFoundError(f"在路径 {MODEL_PATH} 下没找到 config.json，请检查路径是否正确！")

# print(f"正在从本地加载模型：{MODEL_PATH} ...")

# try:
#     tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH, local_files_only=True, trust_remote_code=True)
#     model = AutoModelForCausalLM.from_pretrained(
#         MODEL_PATH,
#         device_map="auto",             
#         dtype = torch.float16,     
#         local_files_only=True,    # 强制不联网
#         trust_remote_code=True
#     )
#     model.eval()
#     print("模型加载成功！")
# except Exception as e:
#     print(f"模型加载失败，错误信息：{e}")
#     exit()
# pipe = pipeline(
#     "text-generation",
#     model=model, 
#     tokenizer=tokenizer,
#     max_new_tokens=512,
#     temperature=0.3,
#     device_map="auto",
#     # 如果你的模型输出包含 prompt，设置这个可以只获取生成部分
#     return_full_text=False 
# )

# local_llm = HuggingFacePipeline(pipeline=pipe)

deepseek = ChatOpenAI(
    model=MODEL,
    api_key=API_KEY,
    base_url=BASE_URL,
    temperature=0.3
)

HuggingFaceEmbeddings_MODEL_PATH = "./model/text2vec-base-chinese"
def get_embeddings():
    return HuggingFaceEmbeddings(
        model_name=HuggingFaceEmbeddings_MODEL_PATH,  # 关键：这里直接写本地路径
        model_kwargs={'device': 'cpu'}, # 如果有 GPU 可以写 'cuda'
        encode_kwargs={'normalize_embeddings': True} # 归一化，通常能提升检索精度
    )

# 之后所有用到 embeddings 的地方都调用这个函数

def init_retriever():
    print("正在加载向量数据库以供 RAG 使用...")

    embeddings = get_embeddings()
    
    vector_db = FAISS.load_local(
        "./faiss_index_nested", 
        embeddings, 
        allow_dangerous_deserialization=True  # 必须开启
    )
    
    # 将数据库转为检索器，search_kwargs={"k": 3} 表示每次找最相关的 3 条
    return vector_db.as_retriever(search_kwargs={"k": 3})

# 创建全局检索器实例
retriever = init_retriever()