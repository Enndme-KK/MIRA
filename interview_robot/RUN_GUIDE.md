## 面试机器人项目启动详解指南

本指南只关注一件事：**如何从零正确启动 `interview_robot` 项目**。  
按顺序一步一步做即可，遇到报错可以对照最后的「常见问题」排查。

---

### 一、获取代码并进入项目目录

假设你已经把仓库放在 `e:\interview_robot` 下，项目结构大致如下：

```text
e:\interview_robot\
└─ interview_robot\
   ├─ main.py
   ├─ resume_score_and_comment.py
   ├─ answer_score_and_comment.py
   ├─ build_db.py
   ├─ load_resource.py
   ├─ notes\
   └─ ...
```

在 PowerShell 或 CMD 中进入项目目录：

```bash
cd e:\interview_robot\interview_robot
```

> **说明**：之后所有命令都以此目录为当前工作目录。

---

### 二、准备 Python 环境

#### 2.1 检查 Python 版本

```bash
python --version
```

要求：**Python 3.9 ~ 3.11** 之间均可（推荐 3.10）。

如果系统里 `python` 命令无效，可以尝试：

```bash
py --version
```

#### 2.2 创建虚拟环境（强烈推荐）

在 `interview_robot` 目录下执行：

```bash
python -m venv .venv
```

激活虚拟环境：

- **Windows（PowerShell）**：

  ```bash
  .venv\Scripts\Activate.ps1
  ```

- **Windows（CMD）**：

  ```bash
  .venv\Scripts\activate.bat
  ```

激活成功后，终端前面通常会多一个 `(.venv)` 前缀。

---

### 三、安装 Python 依赖

当前项目还没有 `requirements.txt`，可以根据源码中用到的库，手动安装一组常用依赖。

在虚拟环境激活状态下执行：

```bash
pip install ^
  langchain-core langchain-community langchain-openai langchain-text-splitters langchain-huggingface ^
  faiss-cpu ^
  pdfplumber rapidocr-onnxruntime ^
  transformers torch ^
  python-dotenv pydantic
```

> 如果你在国内网络环境下，安装较慢，可以先配置 pip 源（如清华镜像），再安装。

可选：安装完成后可以用下面命令大致检查一下是否有缺失：

```bash
python - << "EOF"
import langchain_core, langchain_community, langchain_openai
import langchain_text_splitters, langchain_huggingface
import faiss
import pdfplumber
import rapidocr_onnxruntime
import transformers, torch
import dotenv, pydantic
print("依赖导入正常。")
EOF
```

如无报错，即依赖基本齐全。

---

### 四、准备本地向量模型（text2vec）

在 `load_resource.py` 中，有如下配置：

```python
HuggingFaceEmbeddings_MODEL_PATH = "./model/text2vec-base-chinese"
```

说明：

- 程序期望你在 `interview_robot/model/text2vec-base-chinese` 目录下放置一个**本地中文向量模型**；
- 推荐模型：`shibing624/text2vec-base-chinese`。

#### 4.1 下载模型到本地（推荐做法）

1. 打开 HuggingFace 对应模型页面（例如 `shibing624/text2vec-base-chinese`）；
2. 将整个模型文件夹下载到本地某个位置，例如：

   ```text
   e:\interview_robot\interview_robot\model\text2vec-base-chinese\
       config.json
       pytorch_model.bin
       tokenizer.json
       ...
   ```

3. 确保 `load_resource.py` 中的路径保持为：

   ```python
   HuggingFaceEmbeddings_MODEL_PATH = "./model/text2vec-base-chinese"
   ```

> 如果你不想本地保存模型，也可以把这个路径改成模型名称（例如 `'shibing624/text2vec-base-chinese'`），让程序自动从互联网下载。但这样第一次运行会花较长时间，并且需要稳定的外网环境。

---

### 五、准备大模型 API（DeepSeek 等）

`load_resource.py` 中使用 `ChatOpenAI` 加载一个兼容 OpenAI 协议的模型：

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

#### 5.1 新建 `.env` 配置文件

在 `interview_robot` 根目录下新建 `.env` 文件（**与 `main.py` 同级**），内容示例：

```ini
PING_API_KEY=你的_API_Key
PING_BASE_URL=你的_模型服务_Base_URL
```

根据你实际使用的大模型服务进行填写：

- `PING_API_KEY`：从你使用的 DeepSeek / 第三方平台获取的 token；
- `PING_BASE_URL`：模型服务的 HTTP 接口地址，比如：
  - `https://api.deepseek.com/v1`
  - 或者你自己搭建的代理地址。

> 注意：`.env` 文件不要提交到公开仓库，以免泄露密钥。

---

### 六、构建本地知识库向量数据库（首次必做）

项目会使用 `notes/` 目录下的 Markdown 文件作为「面经 / 知识库」，通过向量检索增强回答打分效果。

构建步骤：

1. 确认 `notes/` 目录存在并有大量 `.md` 文件（项目中已经有）。
2. 在项目根目录执行：

   ```bash
   python build_db.py
   ```

该脚本会：

- 递归加载 `notes` 下所有 `.md` 文件；
- 使用 `RecursiveCharacterTextSplitter` 按约 800 字符一块切分；
- 使用 `HuggingFaceEmbeddings` 将每个文本块向量化；
- 使用 `FAISS` 构建向量数据库，并保存到 `./faiss_index_nested` 目录。

运行过程你会在终端看到类似输出：

- `开始递归加载目录: ./notes ...`
- `成功加载文件总数: XXX`
- `切分完成，生成 XXX 个知识块。`
- `✅ 递归数据库构建完成，保存至: ./faiss_index_nested`

只要看到最后一行带 ✅ 的提示，说明构建成功。

> 后续如果你对 `notes/` 内容有较大调整，建议重新运行一次 `python build_db.py` 更新向量库。

---

### 七、启动命令行面试机器人

完成上述准备后，就可以启动主程序了。

确保当前仍在：

```bash
e:\interview_robot\interview_robot
```

#### 7.1 运行主程序

```bash
python main.py
```

程序会依次提示你输入信息，整体流程如下。

#### 7.2 会话 ID

首先会提示：

```text
用户的ID：
```

任意输入一个字符串即可，例如：

```text
用户的ID：user_001
```

> 这个 ID 会用来区分和存储历史对话（`chat_history.db`），相同 ID 的多次调用可以共享上下文。

#### 7.3 选择模式：简历评分 / 回答评分

接着会显示：

```text
请输入你想要得到的内容评分，
简历：1
回答：2
```

- 输入 `1` → 进入 **简历评分模式**；
- 输入 `2` → 进入 **面试回答评分模式**。

下面分别说明两种模式的交互过程。

---

### 八、模式一：简历评分与点评

当你在模式选择处输入 `1` 后，终端会提示：

```text
请输入简历的地址，千万不要带双引号!!!：
```

此处需要输入一个 **PDF 文件的绝对路径或相对路径**，例如：

- 绝对路径示例：

  ```text
  D:\resumes\张三-后端工程师.pdf
  ```

- 相对路径示例（如果简历就放在项目根目录）：

  ```text
  .\张三-后端工程师.pdf
  ```

> 注意：**不要在路径外再加一层引号**（`"` 或 `'`），代码内部已经做了去引号处理。

接下来会提示岗位名称：

```text
请输入要应聘的岗位：
```

例如：

```text
请输入要应聘的岗位：Java 后端工程师
```

然后程序会输出：

```text
正在分析......
```

内部流程：

1. 使用 `load_pdf()` 函数读取 PDF 内容：
   - 优先用 `pdfplumber` 读取文本层；
   - 如果文本很少（疑似扫描版 PDF），会自动启用 `RapidOCR` 对每页图片做 OCR。
2. 将读出的文本连同岗位信息送入大模型；
3. 大模型返回结构化 JSON，字段包括：
   - `education_score`（学历分）
   - `experience_score`（经历分）
   - `skill_score`（技能分）
   - `final_score`（最终得分）
   - `reasoning`（打分理由）
   - `comment`（建议）

最后你会在终端看到类似：

```text
学历分: 80
经历分: 75
技能分: 85
---
最终得分: 80
犀利点评: ...
建议: ...
```

---

### 九、模式二：面试回答评分（RAG 增强）

当你在模式选择处输入 `2` 后，终端会依次询问：

```text
请输入面试的问题：
请输入面试的岗位：
请输入应聘者的回答：
```

例如：

- 问题：`请你讲一下 Java 中的 HashMap 实现原理`
- 岗位：`Java 后端工程师`
- 回答：填入候选人说的内容。

内部流程：

1. 使用 `retriever.invoke(question)` 在本地 FAISS 向量库中检索与问题相关的知识片段；
2. 将检索到的 `context` + 问题 + 岗位 + 候选人回答一起交给大模型；
3. 模型根据上下文给出一个结构化 JSON（见 `answer_Output`）：
   - `score`：打分（0-100）
   - `comment`：专业评价、优缺点和改进建议

终端最终输出类似：

```text
分数: 82
评论: 回答比较全面，但对扩容机制描述不够准确，建议补充...
```

---

### 十、常见问题排查（FAQ）

**1. 提示找不到 `faiss_index_nested` 或加载向量库失败**

- 确认是否执行过：

  ```bash
  python build_db.py
  ```

- 确认当前工作目录是 `interview_robot`，且 `./faiss_index_nested` 目录已经生成。

---

**2. 报错：`PING_API_KEY` 或 `PING_BASE_URL` 为空 / 未设置**

- 确认 `.env` 文件与 `main.py` 同级；
- 用文本编辑器打开 `.env`，检查是否有：

  ```ini
  PING_API_KEY=...
  PING_BASE_URL=...
  ```

- 修改后，重新启动程序（`python main.py`）。

---

**3. 报错：加载 `text2vec-base-chinese` 模型失败 / 找不到 `config.json`**

- 确认本地路径：`interview_robot/model/text2vec-base-chinese/` 下确实包含模型文件；
- 如果你使用的是在线模型名称，而非本地目录：
  - 将 `HuggingFaceEmbeddings_MODEL_PATH` 改为 `'shibing624/text2vec-base-chinese'`；
  - 确保网络可以访问 HuggingFace。

---

**4. PDF 内容读取为空 / OCR 结果很少**

- 确认 PDF 文件路径正确，且无权限问题；
- 对扫描质量很差的 PDF，OCR 可能效果一般，会导致模型打分依据不足，此时终端会有警告：
  - `警告：PDF内容似乎为空或读取失败，模型可能在‘幻觉’打分。`

---

完成以上步骤后，整个面试机器人项目就可以稳定运行了。  
如果你在某一步遇到具体报错，可以把终端报错信息贴出来，我可以帮你进一步精准排查。+

