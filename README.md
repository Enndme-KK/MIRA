# MIRA

MIRA 是一个面向求职者的 AI 模拟面试与专项训练平台。项目提供 Vue 3 前端、Flask 后端、RAG 知识库、文本面试、数字人面试、专项题库、内容社区、个人成长记录和管理员监管控制台，适合用于面试练习、知识沉淀和平台化演示。

## 项目亮点

- **AI 模拟面试**：支持文字面试、数字人视频面试、追问对话、面试结束评分与记录沉淀。
- **专项训练题库**：围绕 Java、Go、Python、MySQL、Redis、操作系统、计算机网络、算法、系统设计等方向进行分主题练习。
- **RAG 知识增强**：支持资料上传、本地向量库检索、知识来源追踪，让回答更贴合项目资料。
- **内容社区与题库文章**：内置社区帖子、知识文章、热门推荐、收藏和个人发布记录。
- **成长轨迹**：记录面试和训练结果，帮助用户复盘表现、查看历史面试详情。
- **管理员监管台**：覆盖用户、会话、系统状态、平台事件、趋势分析和并发指标。
- **可配置 AI/语音能力**：对接 OpenAI-compatible LLM、讯飞数字人、阿里云 NLS、实时语音识别等能力。

## 项目截图

> 截图文件位于 [`ph`](ph) 目录。以下展示覆盖首页、登录注册、模拟面试、专项训练、知识社区、个人中心和后台监管等主要页面。

| 项目界面 | 项目界面 |
| --- | --- |
| ![MIRA 项目截图 01](ph/03b559bd7cde658f610f665bc915288c.png) | ![MIRA 项目截图 02](ph/0a3b194f64e9d986decfad87fa54474c.png) |
| ![MIRA 项目截图 03](ph/133cd50d3ae7588c4770a6050561ec29.png) | ![MIRA 项目截图 04](ph/1973b3c7afb89a33069ee36efa9c741d.png) |
| ![MIRA 项目截图 05](ph/2a8891c95ecb6e4b95e32160439768c2.png) | ![MIRA 项目截图 06](ph/352cba4d4fd856ff1d55ecc02a0e29f4.png) |
| ![MIRA 项目截图 07](ph/37796bb7c97b0219750014be459f646b.png) | ![MIRA 项目截图 08](ph/694a5e451617d23cffb2be71b2103168.png) |
| ![MIRA 项目截图 09](ph/710c793138ac00d9cb4fdda5c9c8f37d.png) | ![MIRA 项目截图 10](ph/8c47c54eaab87f8d8f78e7cf33cc294f.png) |
| ![MIRA 项目截图 11](ph/8d75dc8ec276343de4fbb0ad55f7ef4e.png) | ![MIRA 项目截图 12](ph/90e35809f45186223754c3d6a6c8e980.png) |
| ![MIRA 项目截图 13](ph/a6769f093f69be95fe59456847c21ebc.png) | ![MIRA 项目截图 14](ph/b3a6493510d62ae1cf151c7553762807.png) |
| ![MIRA 项目截图 15](ph/c501f4e6835ddaf3991e27d84d3ad4f7.png) | ![MIRA 项目截图 16](ph/c5451bace5689f9aad1311c5ffce1010.png) |
| ![MIRA 项目截图 17](ph/e0182459b4b8df49e238412921ee15d2.png) | ![MIRA 项目截图 18](ph/f00f41d692cd4c85bdd42f747d9a80e8.png) |
| ![MIRA 项目截图 19](ph/fb2fbd3b5c3c93bff66951f314a83e9c.png) |  |

## 功能模块

### 用户端

- 首页：平台介绍、热门推荐、功能入口和引导信息。
- 登录注册：用户登录、注册、登录态维护和首次偏好引导。
- 模拟面试：提供文字面试和数字人面试两种模式。
- AI 助手：面向求职准备的对话式问答。
- 专项练习：按岗位或技术方向进入练习会话，提交答案后生成训练记录。
- 题库知识：浏览文章、查看详情、发布内容、收藏文章。
- 社区互动：发布帖子、查看详情、点赞收藏、浏览热门内容。
- 个人中心：管理帖子、收藏、面试记录、训练记录、成长轨迹和账号设置。

### 管理端

- 任务控制：查看核心业务指标和平台运行概览。
- 面试会话：追踪面试会话状态。
- 服务实例：查看后端服务和依赖状态。
- 趋势分析：查看访问、训练、面试等趋势数据。
- 平台事件：记录和检索平台事件。
- 用户概览：查看用户列表、活跃状态和管理员权限。

## 技术栈

| 模块 | 技术 |
| --- | --- |
| 前端 | Vue 3、Vue Router、Vite、Sass、Tailwind CSS |
| 后端 | Python、Flask、SQLAlchemy、MySQL、SQLite |
| AI 对话 | OpenAI-compatible SDK、SiliconFlow、Chunfeng-compatible LLM |
| RAG | LangChain、FAISS、sentence-transformers、本地知识库 |
| 语音/数字人 | 讯飞数字人 SDK、阿里云 NLS、实时语音识别接口 |
| 内容与训练 | Markdown 题库、社区文章、专项训练导入脚本 |

## 目录结构

```text
MIRA/
├── MIRA/                 # Vue 3 前端应用
├── backend/              # Flask 后端服务与 API
├── interview_robot/      # RAG/面试机器人相关脚本、笔记与向量库配置
├── avatar-sdk-web_demo/  # 数字人 SDK 示例
├── deploy/               # 部署脚本与 Nginx 配置
├── docs/                 # 文档与旧版截图
├── ph/                   # README 项目截图
├── RUNNING_GUIDE.md      # 更详细的运行说明
└── README.md
```

## 本地运行

### 1. 启动后端

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python run.py
```

默认后端地址：

```text
http://127.0.0.1:8000
```

健康检查：

```text
GET /api/health
```

### 2. 启动前端

```bash
cd MIRA
npm install
copy .env.example .env
npm run dev
```

默认前端地址以 Vite 输出为准。项目默认通过 `VITE_API_BASE=/api` 请求后端，本地开发时由 `MIRA/vite.config.js` 代理到 Flask 服务。

更多启动、数据库、管理员账号和 RAG 构建说明见 [`RUNNING_GUIDE.md`](RUNNING_GUIDE.md) 与 [`backend/README.md`](backend/README.md)。

## 环境变量

前端 API 地址由环境变量控制：

```env
VITE_API_BASE=/api
```

后端主要变量包括：

- `AUTH_SECRET_KEY`：后端登录 token 签名密钥。
- `MYSQL_HOST` / `MYSQL_PORT` / `MYSQL_USER` / `MYSQL_PASSWORD` / `MYSQL_DB`：MySQL 连接信息。
- `DB_FALLBACK_TO_SQLITE` / `SQLITE_DB_PATH`：本地开发 SQLite 兜底配置。
- `SILICONFLOW_API_KEY` / `SILICONFLOW_BASE_URL` / `SILICONFLOW_MODEL`：面试对话和评分使用的 LLM 配置。
- `CHUNFENG_API_KEY` / `CHUNFENG_BASE_URL` / `CHUNFENG_MODEL`：专项训练解析使用的可选 LLM 配置。
- `RAG_INDEX_PATH` / `RAG_EMBEDDINGS_MODEL_PATH` / `RAG_NOTES_DIR`：RAG 向量库、嵌入模型和资料目录。
- `ALIYUN_ACCESS_KEY_ID` / `ALIYUN_ACCESS_KEY_SECRET` / `ALIYUN_NLS_APP_KEY`：阿里云语音服务。
- `RTASR_APP_ID` / `RTASR_API_KEY`：实时语音识别服务。
- `VITE_AVATAR_*`：浏览器端数字人 SDK 配置。

不要在源码中硬编码服务器 IP、API 域名或真实密钥。真实密钥只应写入本地 `.env` 或部署平台环境变量。

## 常用接口

```text
POST /api/auth/register
POST /api/auth/login
GET  /api/auth/me
POST /api/interview/chat
POST /api/interview/end
GET  /api/interview/records
POST /api/evaluation/score
POST /api/knowledge/upload
GET  /api/practice/jobs
POST /api/practice/sessions
GET  /api/growth/trajectory
GET  /api/admin/overview
GET  /api/admin/system
GET  /api/admin/events
```

## 数据与安全

以下内容不应提交到公开仓库：

```text
.env
.env.*
node_modules/
dist/
*.db
*.sqlite
*.sqlite3
*.sql
interview_robot/faiss_index*/
interview_robot/model/
```

如果真实密钥、数据库转储或用户数据曾经出现在本地项目文件中，建议立即在对应平台轮换或作废。提交前请确认待提交列表中没有 `.env`、数据库、SQL 转储、本地模型、向量索引或其它敏感产物。
