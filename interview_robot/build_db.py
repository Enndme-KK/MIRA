import os
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

# 配置路径
# 即使 interview_data 下有 'algorithm/leetcode', 'backend/python' 等多级子目录也能处理
MD_DIR = "./notes"  
SAVE_PATH = "./faiss_index_nested"
LOCAL_EMBEDDINGS_PATH = "./model/text2vec-base-chinese"

def build_nested_md_db():
    print(f"开始递归加载目录: {MD_DIR} ...")
    
    # 1. 递归加载所有子文件夹下的 .md 文件
    loader = DirectoryLoader(
        MD_DIR, 
        glob="**/*.md",  # 核心：递归匹配
        loader_cls=TextLoader, 
        loader_kwargs={'encoding': 'utf-8'},
        show_progress=True, # 显示进度条
        use_multithreading=True # 多线程加速加载大量文件
    )
    
    try:
        documents = loader.load()
        print(f"成功加载文件总数: {len(documents)}")
    except Exception as e:
        print(f"加载过程中出错: {e}")
        return

    # 2. 文本切分
    # 针对面经或技术手册，600-800 字符通常能包含一个完整的问答
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=800, 
        chunk_overlap=80,
        separators=["\n## ", "\n### ", "\n\n", "\n", " "]
    )
    docs = text_splitter.split_documents(documents)
    print(f"切分完成，生成 {len(docs)} 个知识块。")

    # 3. 初始化 Embedding
    # 优先使用本地模型，避免联网下载
    embeddings_model = LOCAL_EMBEDDINGS_PATH if os.path.exists(LOCAL_EMBEDDINGS_PATH) else "shibing624/text2vec-base-chinese"
    print(f"Embedding 模型: {embeddings_model}")
    embeddings = HuggingFaceEmbeddings(model_name=embeddings_model)

    # 4. 构建并本地保存
    os.makedirs(SAVE_PATH, exist_ok=True)
    vector_db = FAISS.from_documents(docs, embeddings)
    vector_db.save_local(SAVE_PATH)
    print(f"✅ 递归数据库构建完成，保存至: {SAVE_PATH}")

if __name__ == "__main__":
    build_nested_md_db()