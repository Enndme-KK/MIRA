# MIRA

MIRA 是一个面向求职练习的 AI 模拟面试平台，包含前端 Web 应用、Flask 后端服务、RAG 知识库、文本/数字人面试、专项训练、社区题库和管理员监控台。

## 项目截图

![MIRA 首页](docs/screenshots/home.png)

![模拟面试入口](docs/screenshots/interview.png)

![题库页面](docs/screenshots/knowledge.png)

![社区页面](docs/screenshots/community.png)

![登录页面](docs/screenshots/login.png)

## 功能概览

- AI 面试：支持文本面试、数字人面试、面试追问和结束评分。
- 专项训练：按岗位创建练习会话，记录答题过程和训练结果。
- 知识库/RAG：支持上传资料，结合本地向量库为回答提供知识来源。
- 内容社区：包含社区帖子、知识文章、热门推荐和收藏能力。
- 用户系统：注册、登录、资料维护、面试记录和成长轨迹。
- 管理员控制台：用户、会话、系统状态、事件和并发指标监控。

## 技术栈

- 前端：Vue 3、Vue Router、Vite、Sass、Tailwind CSS
- 后端：Python、Flask、SQLAlchemy、MySQL/SQLite、OpenAI-compatible SDK
- AI/RAG：LangChain、FAISS、sentence-transformers
- 语音/数字人：讯飞数字人 SDK、阿里云 NLS、实时语音识别接口

## 目录结构

```text
MIRA/
├── MIRA/                 # Vue 前端
├── backend/              # Flask 后端
├── interview_robot/      # RAG/面试机器人相关脚本与资料
├── deploy/               # 部署脚本与 Nginx 配置
├── docs/screenshots/     # README 截图
└── RUNNING_GUIDE.md      # 更详细的运行说明
```

## 本地运行

### 1. 后端

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python run.py
```

默认后端地址为 `http://127.0.0.1:8000`，健康检查接口为：

```text
GET /api/health
```

### 2. 前端

```bash
cd MIRA
npm install
copy .env.example .env
npm run dev
```

默认前端地址为 `http://localhost:8080`。本地开发时 `VITE_API_BASE=/api`，请求会通过 `MIRA/vite.config.js` 代理到 `http://127.0.0.1:8000`。

## API 配置修改说明

前端 API 地址统一由环境变量控制：

```env
VITE_API_BASE=/api
```

本次已将生产环境里写死的公网 API 地址改回相对路径 `/api`。部署时推荐继续使用 `/api`，再由 Nginx 或反向代理转发到后端 Flask 服务。

如确实需要直接请求远程后端，可在部署平台或本地 `.env.production` 中设置：

```env
VITE_API_BASE=https://your-domain.example.com/api
```

不要在源码中硬编码服务器 IP、API 域名或密钥。

常用接口包括：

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
```

## 环境变量与密钥

项目需要的真实密钥请只写入本地 `.env` 或部署平台环境变量。以下文件已加入 `.gitignore`，不应提交到 GitHub：

```text
.env
.env.*
node_modules/
dist/
*.db
*.sql
interview_robot/faiss_index*/
interview_robot/model/
```

需要配置的主要变量：

- `SILICONFLOW_API_KEY`：硅基流动或兼容 OpenAI 的 LLM Key。
- `CHUNFENG_API_KEY`：专项训练建议生成使用的可选 LLM Key。
- `ALIYUN_ACCESS_KEY_ID` / `ALIYUN_ACCESS_KEY_SECRET` / `ALIYUN_NLS_APP_KEY`：阿里云语音服务。
- `RTASR_APP_ID` / `RTASR_API_KEY`：实时语音识别服务。
- `VITE_AVATAR_*`：讯飞数字人相关配置。注意这些变量会打包到浏览器端，不要把高权限后端密钥放到 `VITE_` 变量里。

## 上传 GitHub 前检查

已清理本地真实密钥，并新增根目录 `.gitignore`。如果这些密钥曾经真实可用，建议在对应平台立即轮换/作废，因为它们已经出现在本机项目文件中。

提交前建议再执行：

```bash
git status --short
git add .
git status --short
```

确认 `.env`、`node_modules`、`dist`、数据库/SQL 转储文件、本地模型和向量索引没有进入待提交列表。当前根目录的 SQL 转储包含用户邮箱、密码哈希和面试记录，不建议公开提交。
