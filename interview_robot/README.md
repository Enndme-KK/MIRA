## 面试机器人（Interview Robot）项目说明

### 1. 项目整体功能概览

**项目定位**：  
这是一个基于 **LangChain + 本地向量数据库 + 大模型（DeepSeek 等）** 的「面试辅助 / 评估」工具，支持：

- **简历评分与点评**
  - 输入：候选人的简历 PDF 路径、目标岗位名称
  - 自动读取 PDF（支持普通文本 PDF 和扫描版 PDF，后者通过 OCR 识别）
  - 使用大模型从学历、经历、技能等维度打分，并给出犀利点评和改进建议
- **面试回答评分与点评（RAG 增强）**
  - 输入：面试问题、岗位名称、候选人回答
  - 先从本地知识库（`notes` 目录下的 Markdown 面经/技术笔记）中做向量检索
  - 将检索到的知识作为上下文，结合大模型，对回答进行专业打分并输出点评
- **知识库构建（离线构建向量库）**
  - 扫描 `notes/` 目录中所有 `.md` 文件（包含子目录）
  - 使用中文向量模型 `text2vec-base-chinese` 做文本向量化
  - 使用 FAISS 构建本地向量数据库 `./faiss_index_nested`，供 RAG 检索使用

核心文件一览：

- `main.py`：项目入口（命令行交互）
- `resume_score_and_comment.py`：简历评分与点评逻辑
- `answer_score_and_comment.py`：面试回答评分与点评逻辑（含 RAG）
- `build_db.py`：从 `notes/` 构建向量数据库
- `load_resource.py`：加载大模型、向量库并初始化检索器 `retriever`
- `test_load.py`：测试加载资源（可选）
- `notes/`：本地知识库（含 LeetCode、数据结构、操作系统、网络、数据库等大量笔记）

---

### 2. 目录结构（关键部分）

```text
interview_robot/
├─ main.py                        # 命令行入口：选择“简历评分”或“回答评分”
├─ resume_score_and_comment.py    # 简历打分 + 建议
├─ answer_score_and_comment.py    # 回答打分 + 建议（带 RAG）
├─ build_db.py                    # 从 notes 构建向量数据库
├─ load_resource.py               # 加载模型/向量库，提供 deepseek 和 retriever
├─ test_load.py                   # 可能用于测试加载资源
├─ .env                           # 存放 API Key 和 Base URL 等敏感配置（本地）
├─ gradio.ipynb                   # Gradio 可视化 Demo 的 Notebook
└─ notes/                         # 大量 Markdown 知识库/题解/笔记
   ├─ 3. 数组中重复的数字.md
   ├─ 4. 二维数组中的查找.md
   ├─ ...
   ├─ Leetcode 题解 - 动态规划.md
   ├─ Java 基础.md
   ├─ MySQL.md
   ├─ Redis.md
   ├─ 设计模式.md
   └─ ...（大量面经 & 技术栈笔记）
```

---

### 3. 运行前的依赖环境与准备工作

#### 3.1 系统与 Python 环境

- **操作系统**：Windows / macOS / Linux 均可
- **Python 版本**：建议 **Python 3.9–3.11**
- 推荐使用虚拟环境（`venv` / `conda`），例如：

```bash
cd interview_robot
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
```

#### 3.2 Python 依赖（常用包清单）

项目中用到的主要第三方库有：

- 大模型 & LangChain 相关：
  - `langchain-core`
  - `langchain-community`
  - `langchain-openai`
  - `langchain-text-splitters`
  - `langchain-huggingface`
- 向量数据库：
  - `faiss-cpu`
- 文本与 PDF 处理：
  - `pdfplumber`
  - `rapidocr-onnxruntime`
- HuggingFace 模型：
  - `transformers`
  - `torch`
- 配置读取：
  - `python-dotenv`
- 校验模型：
  - `pydantic`

可以先根据上面列表手动安装一版（示例）：

```bash
pip install ^
  langchain-core langchain-community langchain-openai langchain-text-splitters langchain-huggingface ^
  faiss-cpu ^
  pdfplumber rapidocr-onnxruntime ^
  transformers torch ^
  python-dotenv pydantic
```

> 建议后续在项目根目录补一个 `requirements.txt`，方便一键安装。

#### 3.3 本地向量模型路径

在 `load_resource.py` 中有配置：

```python
HuggingFaceEmbeddings_MODEL_PATH = "./model/text2vec-base-chinese"
```

说明：

- 期望你在 `interview_robot/model/text2vec-base-chinese` 下放置一个 **本地的中文向量模型**（例如 HuggingFace 上的 `shibing624/text2vec-base-chinese` 下载到本地）。
- `get_embeddings()` 会使用这个本地路径初始化 `HuggingFaceEmbeddings`，并指定 `device='cpu'`，无需 GPU 也可运行。

如果暂时没有本地模型，也可以把 `model_name` 改成线上模型名（例如 `'shibing624/text2vec-base-chinese'`），但需要联网且首次会自动下载。

#### 3.4 RAG 向量库路径

`build_db.py` 和 `load_resource.py` 中共有配置：

- 知识库目录：`./notes`
- 向量库保存/加载路径：`./faiss_index_nested`

确保：

- `interview_robot/notes/` 目录存在且包含 `.md` 文件（当前已存在）
- 首次使用前先运行 `build_db.py` 生成 `faiss_index_nested` 目录

#### 3.5 大模型 API 配置（DeepSeek 等）

在 `load_resource.py` 中：

```python
import dotenv
dotenv.load_dotenv(".env")
API_KEY = os.getenv("PING_API_KEY")
BASE_URL = os.getenv("PING_BASE_URL")

deepseek = ChatOpenAI(
    model='DeepSeek-V3.2',
    api_key=API_KEY,
    base_url=BASE_URL,
    temperature=0.3
)
```

说明：

- 项目使用 `ChatOpenAI` 接入一个兼容 OpenAI 协议的大模型，模型名为 `'DeepSeek-V3.2'`。
- 需要在项目根目录下创建 `.env` 文件，内容示例：

```ini
PING_API_KEY=你的_API_Key
PING_BASE_URL=你的_模型服务_Base_URL
```

- 启动前请确保：
  - `.env` 文件存在且配置正确
  - 你有可用的 DeepSeek / 其他兼容 OpenAI 的大模型服务

---

### 4. 首次使用：构建本地知识库向量数据库

运行前，先构建 RAG 用的向量库。

在项目根目录 `interview_robot/` 下执行：

```bash
python build_db.py
```

脚本会：

1. 递归读取 `notes/` 目录下所有 `.md` 文件  
2. 使用 `RecursiveCharacterTextSplitter` 将文档切成较小知识块（chunk size 800、overlap 80）
3. 使用 `HuggingFaceEmbeddings` 对文本做向量化
4. 构建 FAISS 向量数据库，并保存到 `./faiss_index_nested`

完成后，`load_resource.py` 中的 `init_retriever()` 即可成功加载该向量库用于检索。

---

### 5. 项目启动方式（命令行交互）

构建完向量库并配置好 `.env` 后，即可运行主程序。

#### 5.1 进入项目根目录并激活环境

```bash
cd interview_robot
# 如果有虚拟环境，记得先激活：
.venv\Scripts\activate  # Windows
```

#### 5.2 启动主程序

```bash
python main.py
```

程序会在终端中与您交互：

1. 输入会话 ID（`session_id`），用于在 `chat_history.db` 中记录/区分历史对话。
2. 选择模式：
   - 输入 `1`：**简历评分模式**
   - 输入 `2`：**问答评分模式**

##### 模式 1：简历评分

交互流程示意：

- 输入：`用户的ID：`
- 输入：`请输入你想要得到的内容评分，简历：1  回答：2` → 选择 `1`
- 输入：`请输入简历的地址，千万不要带双引号!!!：`
  - 例如：`D:\resumes\张三-后端工程师.pdf`
- 输入：`请输入要应聘的岗位：`
  - 例如：`Java 后端工程师`

程序会：

- 使用 `load_pdf` 读取 PDF 文本（如必要会用 OCR）
- 调用大模型 `deepseek` 生成结构化 JSON（`resume_Output`）
- 在终端打印：
  - 学历分
  - 经历分
  - 技能分
  - 最终得分
  - 犀利点评
  - 建议

##### 模式 2：问答评分（RAG）

交互流程示意：

- 输入：`用户的ID：`
- 输入：`请输入你想要得到的内容评分，简历：1  回答：2` → 选择 `2`
- 输入：`请输入面试的问题：`
- 输入：`请输入面试的岗位：`
- 输入：`请输入应聘者的回答：`

程序会：

- 使用 `retriever` 在本地向量库中检索与问题/岗位相关的知识上下文
- 将上下文 + 问题 + 回答一起喂给大模型
- 最终打印：
  - `分数: ...`
  - `评论: ...`

---

### 6. 其他补充

- `gradio.ipynb`：基于 Gradio 的交互式 Web Demo，可在 Jupyter / VSCode Notebook 中运行，将命令行交互改为网页界面。
- `test_load.py`：用于测试模型或向量库加载是否正常，可在环境调通后运行进行检查。

---

**总结**：

- **项目核心**：通过 RAG + 大模型对简历和面试回答进行自动评分和点评。
- **启动顺序**：安装依赖 → 准备本地向量模型 → 运行 `build_db.py` 构建向量库 → 配置 `.env` → 运行 `python main.py` 进行交互。

