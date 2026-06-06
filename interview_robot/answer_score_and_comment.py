from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from pydantic import BaseModel,Field
from langchain_core.runnables import RunnableWithMessageHistory
from langchain_community.chat_message_histories import SQLChatMessageHistory
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

class answer_Output(BaseModel):
    score: int = Field(description="回答的评分(0-100)")
    comment: str = Field(description="对回答的专业评价、优缺点分析及改进建议")

def get_session_history(session_id:str):
    """从内存中的历史消息列表中 返回历史聊天消息"""
    return SQLChatMessageHistory(
        session_id=session_id,
        connection='sqlite:///chat_history.db'
    )

def answer_score_and_comment(question, post, answer, llm, retriever, session_id):
    relevant_docs = retriever.invoke(question)
    context = "\n".join([doc.page_content for doc in relevant_docs])

    answer_parser = JsonOutputParser(pydantic_object=answer_Output)
    answer_format_instructions = answer_parser.get_format_instructions()

    prompt = ChatPromptTemplate.from_messages([
        ("system", (
            "你是一个专业且具有人性的算法面试助手...\n" # 省略部分内容
            "必须严格遵守以下 JSON 格式输出：\n"
            "{answer_format_instructions}"
        )),
        MessagesPlaceholder(variable_name="chat_history"),
        ("user", "{answer}"),
    ])

    input_data = {
        "question": question,
        "post": post,
        "context": context,
        "answer_format_instructions": answer_format_instructions,
        "answer": answer 
    }

    base_chain = prompt | llm 

    chain_with_message_history = RunnableWithMessageHistory(
        base_chain,
        get_session_history,
        input_messages_key='answer',
        history_messages_key='chat_history'
    )

    ai_message = chain_with_message_history.invoke(
        input_data, 
        config={"configurable": {"session_id": session_id}}
    )


    try:
        res = answer_parser.invoke(ai_message)
    except Exception as e:
        res = {"score": 0, "comment": f"解析失败: {str(e)}"}

    return res