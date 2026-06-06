from answer_score_and_comment import answer_score_and_comment
from resume_score_and_comment import resume_score_and_comment
from load_resource import deepseek, retriever

from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables import RunnableWithMessageHistory
from langchain_community.chat_message_histories import SQLChatMessageHistory


def get_session_history(session_id: str):
    return SQLChatMessageHistory(
        session_id=session_id,
        connection="sqlite:///chat_history.db",
    )


def free_chat(llm, session_id: str):
    """自由对话模式：可以与大模型多轮聊天"""
    print("进入自由对话模式，输入 'exit' 或 '退出' 结束对话。\n")

    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "你是一个专业且友好的面试辅导助手，可以回答用户的职业规划、面试技巧、技术问题等。",
            ),
            MessagesPlaceholder(variable_name="chat_history"),
            ("user", "{user_input}"),
        ]
    )

    base_chain = prompt | llm
    chain_with_history = RunnableWithMessageHistory(
        base_chain,
        get_session_history,
        input_messages_key="user_input",
        history_messages_key="chat_history",
    )

    while True:
        user_input = input("我：").strip()
        if user_input.lower() in {"exit", "quit"} or user_input in {"退出", "q"}:
            print("已退出自由对话模式。")
            break

        ai_message = chain_with_history.invoke(
            {"user_input": user_input},
            config={"configurable": {"session_id": session_id}},
        )

        reply = getattr(ai_message, "content", str(ai_message))
        print(f"面试机器人：{reply}\n")


def main():
    session_id = input("用户的ID：")
    try:
        status = int(
            input("请选择功能：\n简历评分：1\n回答评分：2\n自由对话：3\n")
        )
    except ValueError:
        print("输入无效，请输入数字 1 / 2 / 3。")
        return

    if status == 1:
        path = input("请输入简历的地址，千万不要带双引号!!!：")
        post = input("请输入要应聘的岗位：")
        print("正在分析......")
        result = resume_score_and_comment(path, post, deepseek, session_id)
        education_score = result["education_score"]
        experience_score = result["experience_score"]
        skill_score = result["skill_score"]
        final_score = result["final_score"]
        reasoning = result["reasoning"]
        comment = result["comment"]

        print(f"\n学历分: {education_score}")
        print(f"经历分: {experience_score}")
        print(f"技能分: {skill_score}")
        print(f"---")
        print(f"最终得分: {final_score}")
        print(f"犀利点评: {reasoning}")
        print(f"建议: {comment}")
    elif status == 2:
        question = input("请输入面试的问题：")
        post = input("请输入面试的岗位：")
        answer = input("请输入应聘者的回答：")
        print("正在结合数据库进行 RAG 分析......")
        res = answer_score_and_comment(
            question, post, answer, deepseek, retriever, session_id
        )
        print(f'分数:{res["score"]}')
        print(f'评论:{res["comment"]}')
    elif status == 3:
        free_chat(deepseek, session_id)
    else:
        print("输入无效，请输入数字 1 / 2 / 3。")


if __name__ == "__main__":
    main()

