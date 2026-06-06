from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
import os

# 1. 配置路径（必须与构建时一致）
SAVE_PATH = "./faiss_index_nested"

HuggingFaceEmbeddings_MODEL_PATH = "./model/text2vec-base-chinese"
def get_embeddings():
    return HuggingFaceEmbeddings(
        model_name=HuggingFaceEmbeddings_MODEL_PATH,  # 关键：这里直接写本地路径
        model_kwargs={'device': 'cpu'}, # 如果有 GPU 可以写 'cuda'
        encode_kwargs={'normalize_embeddings': True} # 归一化，通常能提升检索精度
    )
def test_db_loading():
    print(f"--- 正在初始化 Embedding 模型 ---")
    embeddings = get_embeddings()

    if not os.path.exists(SAVE_PATH):
        print(f"❌ 错误：在 {SAVE_PATH} 找不到数据库文件！")
        return

    print(f"--- 正在从 {SAVE_PATH} 加载数据库 ---")
    try:
        # 加载数据库
        # 注意：allow_dangerous_deserialization=True 是加载本地 FAISS 文件的必需参数
        vector_db = FAISS.load_local(
            SAVE_PATH, 
            embeddings, 
            allow_dangerous_deserialization=True
        )
        print("✅ 数据库加载成功！")

        # 2. 测试检索功能
        query = input("\n请输入一个你想检索的关键词（例如“Python”、“算法”）：")
        print(f"正在检索与 '{query}' 相关的内容...")
        
        # 检索最相关的 3 个片段
        docs = vector_db.similarity_search(query, k=3)

        print("\n--- 检索结果 ---")
        if not docs:
            print("没有找到匹配的内容。")
        else:
            for i, doc in enumerate(docs):
                print(f"\n结果 {i+1}:")
                # 打印来源文件路径
                print(f"【来源】: {doc.metadata.get('source', '未知')}")
                # 打印内容摘要
                content = doc.page_content.replace('\n', ' ')
                print(f"【内容】: {content[:200]}...") 
                print("-" * 50)

    except Exception as e:
        print(f"❌ 加载或检索失败，错误信息: {e}")

if __name__ == "__main__":
    test_db_loading()