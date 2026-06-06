# MIRA 服创项目：项目说明与运行指南

本文档说明项目结构、功能模块，以及从零启动前后端与相关服务的**详细步骤**。适用于 Windows（PowerShell / CMD）、使用 XAMPP MySQL 与 conda/venv 的本地开发环境。

---

## 一、项目概述

### 1.1 项目名称与用途

- **项目名称**：MIRA（服创）
- **用途**：面向求职/面试场景的**智能模拟面试与知识社区**。支持：
  - **模拟面试**：文字面试、虚拟数字人面试，结合 RAG 知识库与大模型生成题目与回答；
  - **专项训练（刷题）**：按岗位/专题抽题练习、提交答案、生成练习报告与错题复盘；
  - **成长轨迹（真实数据统计）**：聚合近 N 天专项训练 + 文字/视频面试记录，展示时间轴、能力分析（本周期 vs 上周期）、趋势（按天真实序列）、里程碑进度等；
  - **社区与题库**：帖子、回复、面经/八股/算法等文章，数据存 MySQL，前端展示；
  - **评分与报告**：综合评分、表达力评分、情绪识别、PDF 报告导出；
  - **管理员监管台**：在账号具备管理员权限时，可访问 `/admin`，查看并发与活跃、面试会话统计、服务/RAG 状态、趋势、平台事件、用户概览（脱敏）等（详见下文 **§4.3**）。

### 1.2 技术栈概览

| 模块       | 技术栈                         | 说明 |
|------------|--------------------------------|------|
| 前端       | Vue 3 + Vite + Vue Router      | 主应用在 `MIRA/`，SPA |
| 数字人     | 讯飞 Avatar SDK（Web）         | 嵌入在 `MIRA` 的数字人面试页，复用 `avatar-sdk-web_demo` 的 SDK |
| 后端       | Flask + Python 3.10+           | 在 `backend/`，提供 REST API |
| 数据库     | MySQL（推荐 XAMPP）            | 用户、面试记录、社区帖子、题库文章等；可回退 SQLite |
| RAG 知识库 | FAISS + 本地 Embedding          | 由 `interview_robot/` 从 Markdown 构建，供面试回答检索 |
| 大模型     | 硅基流动（DeepSeek-V3.2 等）   | 面试对话、评分、报告生成 |
| 可选       | 讯飞 RTASR、情绪/表达力模型    | 实时语音转写、表情与表达力分析（见 `my_work/`） |

### 1.3 目录结构（项目根目录）

```text
项目根目录（例如 E:\服创）
├── MIRA/                    # 前端：Vue3 + Vite，页面与路由
│   ├── src/
│   │   ├── api/             # 请求封装（interview、auth、community、knowledge、practice、training、growth 等）
│   │   │   ├── growth.js    # 成长轨迹：GET /api/growth/trajectory
│   │   │   └── training.js  # 个人中心专项训练记录列表/删除
│   │   ├── views/           # 页面（首页、模拟面试、社区、题库、个人中心、Admin 监管台等）
│   │   │   └── Profile/growth/
│   │   │       ├── index.vue          # 成长轨迹页入口（Tab：时间轴/能力分析/里程碑）
│   │   │       └── views/             # 三个 stitch 原型对应页面（_1/_3/_2）
│   │   ├── router/          # 路由配置
│   │   └── shared/          # 共享状态与本地数据
│   ├── package.json
│   └── vite.config.js
├── backend/                 # 后端：Flask + MySQL + RAG
│   ├── app/
│   │   ├── api/routes/      # 接口（health、interview、evaluation、knowledge、community、auth、asr、activity、admin、events、practice、growth 等）
│   │   │   ├── practice.py  # 专项训练：抽题/提交/报告/个人中心训练记录
│   │   │   └── growth.py    # 成长轨迹聚合：/api/growth/trajectory（真实统计）
│   │   ├── core/            # 配置、鉴权、日志
│   │   ├── db/              # 数据库模型与会话
│   │   ├── services/        # 业务逻辑（面试、评分、RAG、知识库上传等）
│   │   └── providers/      # 大模型、ASR 等外部服务
│   ├── scripts/             # 脚本：种子数据、CSDN 爬虫
│   ├── run.py               # 启动入口
│   ├── requirements.txt
│   └── .env.example         # 环境变量示例，需复制为 .env
├── interview_robot/         # RAG：从 notes/*.md 构建 FAISS 向量库
│   ├── notes/               # Markdown 知识源（面经、八股等）
│   ├── faiss_index_nested/   # 构建产物（index.faiss、index.pkl）
│   ├── model/               # 本地 Embedding 模型（如 text2vec-base-chinese）
│   └── build_db.py          # 构建脚本
├── avatar-sdk-web_demo/     # 讯飞数字人 SDK Demo（被 MIRA 引用）
├── CSDN/                    # CSDN 爬虫抓取结果（文章 JSON + Markdown）
├── my_work/                 # 实验脚本（表达力、情绪等）
├── RUNNING_GUIDE.md         # 本文档
└── （其他文档或配置）
```

---

## 二、环境与前置准备（一次性）

### 2.1 必需软件

- **Python**：3.10 或以上（推荐使用 venv 或 conda 独立环境）
- **Node.js**：用于运行前端（建议 18 / 20 / 22 / 24 LTS；过旧或过新都可能导致 Vite 依赖不兼容）
- **MySQL**：用于主业务数据（推荐通过 XAMPP 安装，端口 3306）
- **浏览器**：Chrome 或 Edge（用于访问前端与数字人）

### 2.2 可选但推荐

- **Git**：克隆与更新代码
- **编辑器/IDE**：如 VS Code、Cursor，便于改配置与看日志

### 2.3 重要说明（Windows + 中文路径）

- 后端使用 **FAISS** 加载 RAG 向量库时，若路径含中文可能报错。
- 项目已做兼容：启动时会创建 **ASCII 路径的目录联接（Junction）** 指向向量库目录，日志中会看到类似：
  - `为 ...\rag_cache\rag_index_ascii <<===>> ...\interview_robot\faiss_index_nested 创建的联接`
  - `RAG: loaded OK ...`
- 若仍有问题，可在 `backend/.env` 中设置 `RAG_ASCII_ALIAS_ROOT=C:\rag_cache` 等纯英文路径后再试。

---

## 三、启动顺序（推荐严格按此顺序）

整体顺序：**先启动 MySQL → 再构建 RAG 向量库 → 再配置并启动后端 → 再配置并启动前端**。

### Step 1：启动 MySQL（XAMPP）

1. 打开 **XAMPP Control Panel**。
2. 对 **MySQL** 点击 **Start**，确保状态为 **Running**（默认端口 3306）。
3. 可选：打开 phpMyAdmin（如 `http://localhost/phpmyadmin`）。

**创建数据库（若尚未创建）：**

- 库名：`fu_chuang`
- 字符集：`utf8mb4`（推荐）

---

### Step 2：构建 RAG 向量库（首次必须执行）

RAG 用于面试回答时从本地知识库检索内容，未构建则后端会报错或降级。

在项目根目录下执行（或在 `interview_robot` 目录下执行）：

```powershell
cd interview_robot
python build_db.py
```

**成功标志：**

- 终端输出：`✅ 递归数据库构建完成，保存至: ./faiss_index_nested`
- 目录内出现：
  - `interview_robot/faiss_index_nested/index.faiss`
  - `interview_robot/faiss_index_nested/index.pkl`

**说明：**

- 脚本会递归读取 `interview_robot/notes` 下所有 `.md` 文件，切块后生成向量并写入 `faiss_index_nested`。
- 若未配置本地 Embedding 模型路径，会尝试使用线上模型（需网络）；推荐在 `interview_robot/model/` 放置 `text2vec-base-chinese` 以离线构建。

---

### Step 3：配置并启动后端（Flask）

#### 3.1 进入后端目录并安装依赖

```powershell
cd backend
pip install -r requirements.txt
```

建议在虚拟环境中执行（例如 `python -m venv .venv` 后 `.venv\Scripts\activate`）。

#### 3.2 配置环境变量 `.env`

1. 在 `backend` 目录下，将 **`.env.example`** 复制为 **`.env`**：
   ```powershell
   copy .env.example .env
   ```
2. 用编辑器打开 **`backend/.env`**，按需修改，**至少保证以下项正确**：

**MySQL（与 XAMPP 一致）：**

```ini
MYSQL_HOST=127.0.0.1
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD=
MYSQL_DB=fu_chuang
```

**大模型（硅基流动）：**

```ini
SILICONFLOW_API_KEY=your-siliconflow-api-key
SILICONFLOW_BASE_URL=https://api.siliconflow.cn/v1
SILICONFLOW_MODEL=deepseek-ai/DeepSeek-V3.2
```

**RAG 路径（默认指向 interview_robot）：**

```ini
RAG_INDEX_PATH=../interview_robot/faiss_index_nested
RAG_EMBEDDINGS_MODEL_PATH=../interview_robot/model/text2vec-base-chinese
RAG_OPTIONAL=1
```

**自动建表与数据库回退：**

```ini
AUTO_CREATE_TABLES=1
DB_FALLBACK_TO_SQLITE=1
```

**说明：**

- 后端启动时会读取 **`.env`**（不是 `.env.example`），未配置的项会使用代码中的默认值。
- `AUTO_CREATE_TABLES=1` 时，缺失的表会自动创建；若你自行建表，可设为 `0`。

#### 3.3 启动后端

```powershell
cd backend
python run.py
```

**启动成功时，终端会出现类似输出：**

- `DB: MySQL connection OK ...` 或使用 SQLite 的提示
- `RAG: loaded OK ... (vectors=xxx)`
- `Running on http://127.0.0.1:8000` 或 `http://0.0.0.0:8000`

默认端口为 **8000**；若需修改，在 `.env` 中设置 `BACKEND_PORT`。

---

### Step 4：配置并启动前端（MIRA）

#### 4.1 安装前端依赖

```powershell
cd MIRA
npm install
```

#### 4.2 配置前端环境变量（可选但推荐）

前端通过 **Vite** 读取以 `VITE_` 开头的环境变量。若未配置，将使用代码内默认值。

在 **`MIRA`** 目录下创建 **`.env`** 文件（若无 `.env.example` 可参考下列内容）：

**后端 API 地址（必配，否则接口请求可能失败）：**

```ini
VITE_API_BASE=http://127.0.0.1:8000/api
```

**数字人（讯飞 Avatar）鉴权（使用数字人面试页时必须配置）：**

```ini
VITE_AVATAR_SERVER_URL=wss://avatar.cn-huadong-1.xf-yun.com/v1/interact
VITE_AVATAR_APP_ID=你的appId
VITE_AVATAR_API_KEY=你的apiKey
VITE_AVATAR_API_SECRET=你的apiSecret
VITE_AVATAR_SCENE_ID=你的sceneId
```

以上鉴权参数需从讯飞开放平台数字人项目中获取；不配置时数字人页会提示缺少参数。

#### 4.3 启动前端开发服务器

```powershell
cd MIRA
npm run dev
```

终端会输出本地访问地址，例如：

- `http://localhost:5173/` 或 `http://127.0.0.1:5173/`

在浏览器中打开该地址即可使用前端。常用入口：

- 首页：`/`
- 模拟面试（文字）：`/interview/text`
- 数字人面试：`/interview/digital-human`
- 社区：`/community`
- 题库：`/knowledge`
- 个人中心 - **成长轨迹**：`/profile/growth`
- 个人中心 - **专项训练记录**：`/profile/training`
- **管理员监管台**（需管理员账号，见 **§4.3**）：`/admin`（默认重定向到 `/admin/dashboard`）

---

## 四、数据库种子与脚本（可选）

### 4.1 社区与题库种子数据

若 MySQL 中 **社区帖子**、**题库文章** 表为空，可执行种子脚本写入与前端展示对应的示例数据：

```powershell
cd backend
python -m scripts.seed_community_knowledge
```

脚本会向 `community_posts`、`community_replies`、`knowledge_articles` 写入预设数据；若表中已有数据，会跳过相应部分。

### 4.2 CSDN 爬虫（抓取文章到本地）

用于按关键词从 CSDN 抓取文章，结果保存在项目根目录下的 **`CSDN`** 文件夹（JSON + 可选 Markdown）：

**交互模式（推荐，按提示输入搜索内容）：**

```powershell
cd backend
python -m scripts.crawl_csdn -i
```

**直接传入搜索词：**

```powershell
python -m scripts.crawl_csdn Vue3 响应式
python -m scripts.crawl_csdn 前端面经
```

更多参数（如 `--max-total`、`--delay`、`--no-md`、`--fallback-only`）见 **`CSDN/README.md`**。

### 4.3 管理员监管台（详细说明）

项目内置一套 **监管控制台**（前端路由前缀 `/admin`，后端 `/api/admin/*`），用于运维与演示时观察平台负载与摘要数据。**不采集面试对话正文、简历等隐私内容**；用户侧列表仅展示脱敏邮箱与聚合字段。

#### 4.3.1 登录方式（无独立管理员登录页）

- 与普通用户相同：在 MIRA **登录页**（`/login`）使用邮箱、密码、图灵验证登录。
- 数据库中该用户的 **`is_admin = 1`** 时，访问 **`/admin`** 进入监管台；否则会被路由到 **`/admin/forbidden`**（无权访问）。
- `/auth/me`（或等价接口）会返回 `is_admin` 字段，前端据此显示导航入口并做路由守卫。

#### 4.3.2 本地一键创建测试管理员（推荐）

在 **`backend`** 目录、已配置 **`.env`** 且数据库可连的前提下执行：

```powershell
cd backend
python scripts/ensure_dev_admin.py
```

成功后可用固定账号登录 MIRA，再打开 `/admin`：

| 项 | 值 |
|----|-----|
| 邮箱 | `admin@mira.local` |
| 密码 | `Admin123456` |

> **安全**：该账号仅用于开发自测；**生产环境务必改密或删除**，勿使用默认密码上线。

#### 4.3.3 将已有账号设为管理员

在 MySQL 中执行（把邮箱换成你的账号）：

```sql
UPDATE user_accounts SET is_admin = 1 WHERE email = 'you@example.com';
```

若表上还没有管理员相关列，可执行（若已开启 `AUTO_CREATE_TABLES=1`，一般会随迁移自动补齐）：

```sql
ALTER TABLE user_accounts ADD COLUMN is_admin TINYINT(1) NOT NULL DEFAULT 0;
ALTER TABLE user_accounts ADD COLUMN last_seen_at DATETIME NULL;
```

更完整的库表说明见 **`backend/README.md`** 中「监管控制台」一节。

#### 4.3.4 前端页面与路由

| 路径 | 说明 |
|------|------|
| `/admin` | 进入监管布局，默认跳到 **任务控制** |
| `/admin/dashboard` | **任务控制**：当前/历史并发、环图参考上限、今日完成面试数、近 60s API 请求数、最近平台事件等 |
| `/admin/sessions` | **面试会话**：内存态活跃会话数、今日按类型（视频/文字）完成统计 |
| `/admin/system` | **服务实例**：后端版本、RAG 是否加载、向量数量等系统摘要 |
| `/admin/analytics` | **趋势分析**：DAU / 完成面试数等按日聚合（依赖后端接口） |
| `/admin/events` | **平台事件**：如并发峰值更新等系统事件列表 |
| `/admin/users` | **用户概览**：分页、脱敏邮箱、注册/最近活跃时间、面试场次、是否管理员 |
| `/admin/forbidden` | 非管理员访问 `/admin` 时的无权提示页 |

监管台 UI 使用独立布局（侧栏 + 顶栏），与主站风格统一。

#### 4.3.5 活跃与「并发」指标（后端如何统计）

- **当前并发**：最近 **`ACTIVITY_TTL_SEC` 秒**（默认 **120**，可在 `backend/.env` 中配置）内，至少发起过一次 **带登录态** `/api/*` 请求的 **去重用户数**。
- **历史最高并发**：上述「当前并发」曾达到过的最大值，持久化在表 **`platform_metrics`**（固定 `id=1`），并可能产生 **平台事件**（如 `peak_concurrent`）。
- 前端在登录后会周期性调用 **`POST /api/activity/ping`**，避免用户仅「挂着页面」却不点操作时被误判为不活跃；**任意带 Bearer 的 `/api/*` 请求**也会刷新该用户在内存中的活跃时间。
- 监管台环图上的 **「/ N 参考上限」** 不是历史峰值，而是部署规模刻度：由环境变量 **`ADMIN_CONCURRENT_RING_CAP`** 控制（默认 **500**），并在 **`GET /api/admin/overview`** 的字段 **`concurrent_reference_max`** 中返回。若实际并发超过该值，环图会自动以「当前值、历史峰值」为下限放大刻度。大型活动可改为 `2000` 等，详见 **`backend/.env.example`** 与 **`backend/README.md`**。

#### 4.3.6 时间与展示说明

- 概览接口中的 **`server_time_utc`** 为服务器 UTC 时间；监管台页面会按 **与「面试记录」列表相同规则** 转为 **本机时区** 的 `YYYY-MM-DD HH:mm`（含事件时间、峰值时间等），避免与候选人端记录卡片出现 8 小时或格式不一致的困扰。

#### 4.3.7 多账号调试（可选）

若同一浏览器需要同时登录 **普通用户** 与 **管理员**，可在 **`MIRA/.env`** 中设置：

```ini
VITE_AUTH_STORAGE=session
```

即使用 `sessionStorage` 保存登录态，**每个标签页可单独登录**（详见 `MIRA/.env.example`）。

#### 4.3.8 管理员相关 API（均需登录且 `is_admin=1`）

基础路径：`/api`（与 `VITE_API_BASE` 一致）。

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/admin/overview` | 监管总览：并发、峰值时间、活跃面试会话、今日面试数、按类型统计、`server_time_utc`、`concurrent_reference_max`、`activity_ttl_sec` 等 |
| GET | `/admin/metrics/daily?days=7` | 按日 DAU / 面试完成等 |
| GET | `/admin/users?page=1&page_size=20` | 用户分页列表（脱敏） |
| GET | `/admin/system` | 服务与 RAG 状态摘要 |
| GET | `/admin/events?limit=50` | 平台事件 |
| POST | `/admin/events/log` | 可选，写入一条平台事件 |

普通登录用户可调用的活跃心跳：

| 方法 | 路径 | 说明 |
|------|------|------|
| POST | `/activity/ping` | 刷新当前用户在 activity 窗口内的活跃时间（需 Bearer） |

---

### 4.4 社区 / 题库 / 热点推荐 / 收藏（详细说明）

这一组功能在前端属于「内容模块」，主要入口与数据流如下：

- **社区列表**：`/community` → `GET /api/content/community/posts`
- **社区帖子详情**：`/community/post/:id` → `GET /api/content/community/posts/:id`
- **题库列表**：`/knowledge` → `GET /api/content/knowledge/articles`
- **题库文章详情**：`/knowledge/article/:id` → `GET /api/content/knowledge/articles/:id`
- **热点推荐（首页）**：`/` → `GET /api/content/hot`
- **我的收藏**：`/profile/favorites` → `GET/POST/DELETE /api/content/favorites*`（需登录）

#### 4.4.1 哪些能力是“后端真实数据”，哪些是“前端本地模拟”

为便于你写文档/做答辩，这里把当前版本的行为口径写清楚：

- **后端真实数据（MySQL 持久化）**：
  - 社区帖子/题库文章的**列表与详情**（来源于数据库种子或爬虫入库）
  - 帖子/文章的 **views（浏览量）**：访问详情接口时后端会自增并落库
  - **热点推荐**：按 views/likes 排序取 Top N（见 `GET /api/content/hot`）
  - **收藏**：对帖子/文章的收藏关系落库（见 `/api/content/favorites*`）
  - **偏好推荐接口（可选）**：`GET /api/content/knowledge/articles/recommend`（基于后端保存的 `career_directions` 计算匹配分；见下文）

- **前端本地模拟（不落库，不影响后端数据）**：
  - 社区发帖（`/community` 的“发布帖子”弹窗）目前只在前端内存/本地状态里生成，刷新页面后仍以**后端列表接口**为准
  - 帖子详情页的**回复**、题库文章详情页的**评论**：当前是前端本地数组追加
  - **点赞/关注**：当前仅前端本地状态切换（不会写入后端）

> 如果你希望“发帖/回复/点赞”也落库，需要后端补充对应的 POST 接口与表结构（当前 `backend/app/api/routes/content.py` 仅提供读取与收藏相关接口）。

#### 4.4.2 社区（Community）接口与参数

基础路径：`/api`。

- **列表**：`GET /content/community/posts`
  - **Query 参数**（均可选）：
    - `category`：分类（如 `面经分享/技术问答/求职吐槽/资源推荐`）
    - `keyword`：关键字（匹配标题/作者/摘要/正文）
    - `page`、`page_size`
  - **返回**：`{ items: [...], total, page, page_size }`

- **详情**：`GET /content/community/posts/:id`
  - **副作用**：会把该帖 `views` +1 并落库
  - **返回**：帖子字段 + `replies`（来自数据库，列表按 id 升序）

#### 4.4.3 题库（Knowledge）接口与参数

- **列表**：`GET /content/knowledge/articles`
  - **Query 参数**：`category`、`keyword`、`page`、`page_size`
  - **返回**：`{ items: [...], total, page, page_size }`

- **详情**：`GET /content/knowledge/articles/:id`
  - **副作用**：会把该文章 `views` +1 并落库

#### 4.4.4 热点推荐（首页）

- `GET /content/hot`
  - **社区热门**：按 `views/likes/id` 排序取 6 条，返回 `id/title/views/replies`
  - **题库热门**：按 `views/likes/id` 排序取 6 条，返回 `id/title/views/likes`

#### 4.4.5 收藏（Favorites）

收藏是当前内容模块里**最完整的“可写入后端”能力**，并且与个人中心的“我的收藏”页面打通。

- `GET /content/favorites`（需登录）
  - **Query 参数**：
    - `type`：`post` / `article` / 空字符串（全部）
    - `page`、`page_size`
  - **返回**：`{ items: [...], total, page, page_size }`

- `GET /content/favorites/exists`（需登录）
  - **Query 参数**：`type`（`post|article`）、`target_id`
  - **返回**：`{ favorited: true|false }`

- `POST /content/favorites`（需登录）
  - **Body**：`{ type: "post"|"article", target_id: number }`
  - **返回**：`{ ok: true, created: true|false }`

- `DELETE /content/favorites`（需登录）
  - **Query 参数**：`type`、`target_id`
  - **返回**：`{ ok: true, deleted: true|false }`

#### 4.4.6 “个性化推送 / 推荐”到底是什么

你提到的“推送”，在当前代码里分两类：

- **前端本地“个性化推荐排序”（不需要后端）**：
  - 首次登录会被路由守卫引导到 `/onboarding`，选择兴趣与岗位
  - 选择结果保存在浏览器 `localStorage`（key 前缀 `mira_push_prefs_`）
  - 题库列表页（`/knowledge`）在“全部 + 未搜索”时，会按偏好关键词对文章进行简单排序（不改变后端数据）

- **后端“推荐接口”（需要后端保存职业方向）**：
  - `GET /api/content/knowledge/articles/recommend`（需登录）
  - 推荐依据来自用户表 `user_accounts.career_directions`（JSON 数组字符串）
  - `career_directions` 可通过 `PUT /api/user/profile` 写入（字段名 `career_directions`）

> 当前前端题库页默认没有调用该推荐接口（它用的是本地偏好排序）。如果你要在演示里体现“后端推荐”，可以在前端改成请求该接口并展示 `career_directions` 回显。

---

## 五、功能自检清单（确认各模块正常）

### 5.1 后端健康与 RAG

- **健康检查**：浏览器或 Postman 访问  
  `GET http://127.0.0.1:8000/api/health`  
  应返回：`{"ok": true}`

- **RAG 状态**：  
  `GET http://127.0.0.1:8000/api/status`  
  返回中 `rag.loaded` 为 `true`，且 `vectors` 有数值

### 5.2 前端与后端联调

- 打开前端首页，能正常加载；
- 进入社区/题库，若有种子数据，应能看到帖子与文章列表；
- 登录/注册、个人中心等依赖后端接口的页面，需保证 `VITE_API_BASE` 指向当前运行的后端地址。

### 5.2.1 成长轨迹（新增模块，自检重点）

进入个人中心后，点击侧栏 **成长轨迹**（`/profile/growth`），检查：

- **时间轴**：能看到专项训练完成事件 + 文字/视频面试完成事件；点击卡片可跳转到对应详情页；
- **能力分析**：
  - 雷达图 **本周期 vs 上周期**：来自真实答题记录统计（无上周期数据时，上周期为 0）；
  - 成长速率：来自本周期相对上周期的真实环比变化（无上周期时显示 `—`）；
  - 趋势分析：按天真实序列（训练：日正确率；面试：日综合分均值），周/月/季对应 7/30/90 天窗口；
- **里程碑**：
  - 圆环进度：严格按「已点亮数 / 总里程碑数」计算；
  - 卡片状态：按你的真实记录点亮（首次训练、首次面试、阈值突破等）。

### 5.3 模拟面试

- **文字面试**：选择岗位、开始面试，输入回答并发送，应收到基于 RAG + 大模型的回复，并可查看引用来源。
- **数字人面试**：进入数字人面试页，若已配置讯飞鉴权，数字人应能初始化并播报；若未配置，页面会提示缺少参数。

### 5.4 知识库上传（扩展 RAG）

- 在面试或知识库相关页面使用「上传资料入知识库」类功能，上传 PDF/Word/Markdown 等；
- 后端会将文件切块并追加到 FAISS 索引；
- 再次进行面试或提问时，新内容可被检索引用。

### 5.5 评分与报告

- 面试结束后使用「生成综合评分」等按钮，会调用后端评分接口（如 `/api/evaluation/final`）；
- 若支持 PDF 报告，会生成并下载包含维度分、雷达图、建议等的报告。

### 5.6 管理员监管台（可选）

- 执行 **`python scripts/ensure_dev_admin.py`** 或使用 SQL 将某账号 **`is_admin=1`**。
- 用该账号在 MIRA 登录后访问 **`/admin`**，应能看到 **任务控制** 与各子页；非管理员访问应进入 **`/admin/forbidden`**。
- 浏览器访问 **`GET /api/admin/overview`**（需在请求头携带该管理员的 `Authorization: Bearer <token>`）应返回 JSON，且 **`current_concurrent`**、**`concurrent_reference_max`** 等字段存在。

---

## 六、后端 API 速查

基础地址：`http://127.0.0.1:8000`（或你配置的 `BACKEND_HOST:BACKEND_PORT`）。

| 方法 | 路径 | 说明 |
|------|------|------|
| GET  | /api/health | 健康检查 |
| GET  | /api/status | RAG 状态（loaded、vectors 等） |
| POST | /api/auth/register | 注册 |
| POST | /api/auth/login | 登录 |
| POST | /api/interview/chat | 面试对话（RAG + 大模型） |
| GET  | /api/interview/records | 面试记录列表 |
| POST | /api/evaluation/final | 结束面试并生成评分/报告 |
| GET  | /api/growth/trajectory?days=30 | **成长轨迹聚合**：events/indices/radar/series/growth/milestones（需 Bearer） |
| GET  | /api/practice/jobs | 专项训练岗位/专题列表 |
| POST | /api/practice/sessions | 创建专项训练会话（抽题） |
| GET  | /api/practice/sessions/<id> | 获取专项训练会话（当前题等） |
| POST | /api/practice/sessions/<id>/answer | 提交答案 |
| GET  | /api/practice/sessions/<id>/report | 练习报告（正确率/错题/建议；专项训练会触发建议缓存） |
| GET  | /api/practice/training/sessions | 个人中心专项训练记录列表（completed） |
| DELETE | /api/practice/training/sessions/<id> | 删除专项训练记录 |
| POST | /api/knowledge/upload | 上传文件入 RAG 知识库 |
| GET  | /api/content/knowledge/articles | 题库文章列表 |
| GET  | /api/content/knowledge/articles/<id> | 题库文章详情（会自增 views） |
| GET  | /api/content/knowledge/articles/recommend | 题库推荐（按用户 `career_directions`；需 Bearer） |
| GET  | /api/content/community/posts | 社区帖子列表 |
| GET  | /api/content/community/posts/<id> | 帖子详情与回复（会自增 views） |
| GET  | /api/content/hot | 首页热点推荐（社区热门 + 题库热门） |
| GET  | /api/content/favorites | 我的收藏列表（需 Bearer） |
| GET  | /api/content/favorites/exists | 是否已收藏（需 Bearer） |
| POST | /api/content/favorites | 添加收藏（需 Bearer） |
| DELETE | /api/content/favorites | 取消收藏（需 Bearer） |
| POST | /api/events/avatar | 数字人会话打点（用于日志等） |
| POST | /api/activity/ping | 刷新登录用户活跃时间（用于并发统计，需 Bearer） |
| GET  | /api/admin/overview | 监管总览（需管理员 + Bearer） |
| GET  | /api/admin/metrics/daily | 按日指标（需管理员） |
| GET  | /api/admin/users | 用户列表分页（需管理员） |
| GET  | /api/admin/system | 系统/RAG 摘要（需管理员） |
| GET  | /api/admin/events | 平台事件（需管理员） |
| POST | /api/admin/events/log | 写入平台事件（需管理员） |

具体请求体与响应格式见各路由实现（`backend/app/api/routes/`）。

---

## 六点五、接口测试（可直接复制运行）

本节提供一套“从 0 到可用”的接口冒烟测试，建议按顺序执行：**健康检查 → 注册/登录 → 内容模块 → 收藏 → 专项训练 → 成长轨迹 → 活跃/事件 →（可选）管理员接口**。

### 6.5.1 约定与准备

- 下面示例以 **PowerShell** 为主（Windows 友好）。
- 若你在非本机运行，把 `http://127.0.0.1:8000` 替换为实际后端地址。
- 建议先在 `backend/.env` 配好 MySQL，并启动后端 `python run.py`。

先设置两个变量（复制执行一次即可）：

```powershell
$BASE="http://127.0.0.1:8000"
$API="$BASE/api"
```

### 6.5.2 1）健康检查与状态

```powershell
Invoke-RestMethod "$API/health"
Invoke-RestMethod "$API/status"
```

期望：
- `/health` 返回 `ok: true`
- `/status` 返回中 `rag.loaded` 为 `true`（若你没构建 RAG 或设置为可选，可能显示降级信息）

### 6.5.3 2）注册 / 登录 / me（拿到 Bearer Token）

注册（也可以跳过直接登录已存在账号）：

```powershell
$email="test_user_$(Get-Random)@mira.local"
$pwd="Test123456"
$regBody=@{email=$email; password=$pwd; nickname="测试用户"} | ConvertTo-Json
$reg=Invoke-RestMethod "$API/auth/register" -Method Post -ContentType "application/json" -Body $regBody
$TOKEN=$reg.token
$TOKEN
```

登录：

```powershell
$loginBody=@{email=$email; password=$pwd} | ConvertTo-Json
$login=Invoke-RestMethod "$API/auth/login" -Method Post -ContentType "application/json" -Body $loginBody
$TOKEN=$login.token
```

调用 `/auth/me`：

```powershell
$H=@{ Authorization="Bearer $TOKEN" }
Invoke-RestMethod "$API/auth/me" -Headers $H
```

### 6.5.4 3）内容模块：社区 / 题库 / 热点

社区帖子列表：

```powershell
Invoke-RestMethod "$API/content/community/posts?page=1&page_size=5"
Invoke-RestMethod "$API/content/community/posts?category=%E6%8A%80%E6%9C%AF%E9%97%AE%E7%AD%94&page=1&page_size=5"
```

取一个帖子 id 后查详情（会自增 views）：

```powershell
$posts=Invoke-RestMethod "$API/content/community/posts?page=1&page_size=1"
$pid=$posts.items[0].id
Invoke-RestMethod "$API/content/community/posts/$pid"
```

题库文章列表：

```powershell
Invoke-RestMethod "$API/content/knowledge/articles?page=1&page_size=5"
Invoke-RestMethod "$API/content/knowledge/articles?keyword=Vue&page=1&page_size=5"
```

取一个文章 id 后查详情（会自增 views）：

```powershell
$arts=Invoke-RestMethod "$API/content/knowledge/articles?page=1&page_size=1"
$aid=$arts.items[0].id
Invoke-RestMethod "$API/content/knowledge/articles/$aid"
```

热点推荐（首页用）：

```powershell
Invoke-RestMethod "$API/content/hot"
```

### 6.5.5 4）收藏（Favorites，需要登录）

检查是否已收藏：

```powershell
Invoke-RestMethod "$API/content/favorites/exists?type=article&target_id=$aid" -Headers $H
```

添加收藏：

```powershell
$favBody=@{type="article"; target_id=$aid} | ConvertTo-Json
Invoke-RestMethod "$API/content/favorites" -Method Post -Headers $H -ContentType "application/json" -Body $favBody
```

拉取收藏列表：

```powershell
Invoke-RestMethod "$API/content/favorites?page=1&page_size=20" -Headers $H
Invoke-RestMethod "$API/content/favorites?type=article&page=1&page_size=20" -Headers $H
```

取消收藏：

```powershell
Invoke-RestMethod "$API/content/favorites?type=article&target_id=$aid" -Method Delete -Headers $H
```

### 6.5.6 5）专项训练（Practice，需要登录）

岗位列表：

```powershell
Invoke-RestMethod "$API/practice/jobs" -Headers $H
```

创建专项训练会话（抽题）：

> 参数结构以 `backend/app/api/routes/practice.py` 为准；不同版本的题库字段可能不同。下面给出“最常见的最小请求体”，若返回 400，请按错误提示补齐字段。

```powershell
$sessBody=@{ job="frontend"; bank_id="default"; num_questions=5 } | ConvertTo-Json
Invoke-RestMethod "$API/practice/sessions" -Method Post -Headers $H -ContentType "application/json" -Body $sessBody
```

若创建成功，会返回 `session_id`，再获取会话详情：

```powershell
$s=Invoke-RestMethod "$API/practice/sessions" -Method Post -Headers $H -ContentType "application/json" -Body $sessBody
$sid=$s.session_id
Invoke-RestMethod "$API/practice/sessions/$sid" -Headers $H
```

提交一道题答案（示例，具体字段以响应中当前题为准）：

```powershell
$ansBody=@{ question_id=1; answer="我的答案" } | ConvertTo-Json
Invoke-RestMethod "$API/practice/sessions/$sid/answer" -Method Post -Headers $H -ContentType "application/json" -Body $ansBody
```

拉取训练报告：

```powershell
Invoke-RestMethod "$API/practice/sessions/$sid/report" -Headers $H
```

个人中心训练记录列表（completed）：

```powershell
Invoke-RestMethod "$API/practice/training/sessions?page=1&page_size=20" -Headers $H
```

### 6.5.7 6）成长轨迹（Growth，需要登录）

```powershell
Invoke-RestMethod "$API/growth/trajectory?days=30" -Headers $H
```

### 6.5.8 7）活跃心跳 / 数字人事件打点

活跃心跳（用于并发统计、DAU）：

```powershell
Invoke-RestMethod "$API/activity/ping" -Method Post -Headers $H
```

数字人事件打点（不需要登录，仅记录日志）：

```powershell
$ev=@{session_id="demo"; status="started"; avatar_id="111204007"; vcn="x4_yezi"; message="ok"} | ConvertTo-Json
Invoke-RestMethod "$API/events/avatar" -Method Post -ContentType "application/json" -Body $ev
```

### 6.5.9 8）（可选）管理员接口测试

前提：当前登录用户 `is_admin = 1`。先执行文档 §4.3 的方式创建/设置管理员，然后重新登录拿到管理员 Token。

```powershell
Invoke-RestMethod "$API/admin/overview" -Headers $H
Invoke-RestMethod "$API/admin/system" -Headers $H
Invoke-RestMethod "$API/admin/events?limit=20" -Headers $H
Invoke-RestMethod "$API/admin/users?page=1&page_size=10" -Headers $H
Invoke-RestMethod "$API/admin/metrics/daily?days=7" -Headers $H
```

写入一条平台事件：

```powershell
$log=@{event_type="admin"; message="smoke test event"} | ConvertTo-Json
Invoke-RestMethod "$API/admin/events/log" -Method Post -Headers $H -ContentType "application/json" -Body $log
```

### 6.5.10 接口测试用例表（速查）

下面这张“用例表”对应本节的可执行命令，适合放到答辩/交付文档里作为验收清单。

```text
ID   方法   路径                                         鉴权            目的/覆盖点                             期望
---- ------ -------------------------------------------- --------------- -------------------------------------- -----------------------------
T01  GET    /api/health                                   无              服务存活                               {"ok": true}
T02  GET    /api/status                                   无              RAG/系统状态                            rag.loaded 字段存在
T03  POST   /api/auth/register                             无              注册 + 拿 token                          返回 token + user
T04  POST   /api/auth/login                                无              登录 + 拿 token                          返回 token + user
T05  GET    /api/auth/me                                   Bearer          登录态校验                               返回 user（含 is_admin 等）
T06  GET    /api/content/community/posts                   无              社区列表 + 分页/筛选                      items/total/page/page_size
T07  GET    /api/content/community/posts/{id}              无              社区详情 + views 自增                    views 增加；replies 数组
T08  GET    /api/content/knowledge/articles                无              题库列表 + 分页/筛选                      items/total/page/page_size
T09  GET    /api/content/knowledge/articles/{id}           无              题库详情 + views 自增                    content/tags 等字段存在
T10  GET    /api/content/hot                               无              首页热点推荐（社区/题库 TopN）             community/knowledge 数组
T11  GET    /api/content/favorites                         Bearer          收藏列表（持久化）                        items/total
T12  GET    /api/content/favorites/exists                  Bearer          是否收藏                                 favorited: true|false
T13  POST   /api/content/favorites                         Bearer          添加收藏（post/article）                  ok/created
T14  DELETE /api/content/favorites                         Bearer          取消收藏                                 ok/deleted
T15  GET    /api/practice/jobs                             Bearer          专项训练岗位/题库入口                     jobs/banks 列表（字段随实现）
T16  POST   /api/practice/sessions                          Bearer          创建训练会话（抽题）                      返回 session_id 等
T17  GET    /api/practice/sessions/{id}                    Bearer          获取训练会话详情                          返回当前题/进度等
T18  POST   /api/practice/sessions/{id}/answer             Bearer          提交答案                                 返回判题/下一题/状态等
T19  GET    /api/practice/sessions/{id}/report             Bearer          训练报告                                 返回正确率/错题/建议等
T20  GET    /api/practice/training/sessions                Bearer          个人中心训练记录                          items 列表
T21  GET    /api/growth/trajectory?days=30                 Bearer          成长轨迹聚合                              events/indices/series 等字段
T22  POST   /api/activity/ping                              Bearer          活跃心跳（并发/DAU）                       {"ok": true}
T23  POST   /api/events/avatar                              无              数字人事件打点（日志）                     {"ok": true}
T24  GET    /api/admin/overview                             Admin+Bearer    监管台总览                                current_concurrent 等字段
T25  GET    /api/admin/system                               Admin+Bearer    系统摘要（DB/RAG/LLM）                    database_ok/rag_loaded 等
T26  GET    /api/admin/events                               Admin+Bearer    平台事件列表                              items 数组
T27  POST   /api/admin/events/log                           Admin+Bearer    写平台事件                                {"ok": true}
```

---

## 六点六、数据库表速览（MySQL）

本项目默认库名为 `fu_chuang`。表名会随版本演进略有差异；以下按当前代码与常见本地库结构整理（你在 phpMyAdmin 中看到的表基本都在这里）。

### 6.6.1 表按模块分组

内容模块（社区 / 题库 / 收藏）：

```text
community_posts        社区帖子（列表/详情数据源，views/likes 等字段）
community_replies      社区回复（帖子详情 replies）
knowledge_articles     题库文章（列表/详情数据源，views/likes/comments 等字段）
user_favorites         用户收藏关系（user_id_fk + target_type + target_id）
```

用户与画像 / 活跃：

```text
user_accounts          用户账号（email/name/password_hash/is_admin/career_directions/last_seen_at 等）
skill_profiles         用户能力画像（成长轨迹/评分聚合可能会用）
user_activity_days     DAU 统计（日活去重表，activity/ping 会写入）
session_ownerships     面试会话归属（user_id_fk <-> session_id_fk）
```

面试（文字/视频）与评分：

```text
interview_sessions     面试会话（会话元信息）
interview_messages     面试消息（对话明细）
evaluation_results     评分/报告结果（final score 等）
```

专项训练（刷题）：

```text
practice_sessions            专项训练会话（user_id_fk / job / bank 等）
practice_questions           会话中的题目
practice_answers             用户作答
practice_bank_questions      题库题目（按 bank/岗位/专题等组织，具体字段见 models）
practice_user_bank_progress  用户在题库中的进度（正确率/完成等）
```

监管台 / 指标 / 事件：

```text
platform_metrics       平台并发峰值等（admin/overview 使用）
admin_events           平台事件（admin/events 列表与 /admin/events/log 写入）
```

### 6.6.1.1 核心表结构与关联（速记版）

> 这是“帮助理解/排查”的速记版，不是完整 DDL。完整字段以 `backend/app/db/models.py` 与你本地 MySQL 为准。

```text
user_accounts
  - id (PK)
  - email, name, password_hash
  - is_admin (0/1)
  - career_directions (JSON 字符串数组，用于 /content/knowledge/articles/recommend)
  - created_at, last_seen_at

community_posts
  - id (PK)
  - title, author, summary, content, category, avatar, source_url
  - views, likes
  - created_at

community_replies
  - id (PK)
  - post_id_fk (FK -> community_posts.id)
  - author, content, avatar, created_at

knowledge_articles
  - id (PK)
  - title, author, summary, content, category, tags(逗号分隔), read_time, source_url
  - views, likes, comments
  - created_at

user_favorites
  - id (PK)
  - user_id_fk (FK -> user_accounts.id)
  - target_type ("post"|"article")
  - target_id (community_posts.id 或 knowledge_articles.id)
  - created_at

user_activity_days
  - id (PK)
  - user_id_fk (FK -> user_accounts.id)
  - activity_date (UTC 日期，DAU 去重)

admin_events
  - id (PK)
  - event_type, message
  - created_at

platform_metrics
  - id (固定 1)
  - max_concurrent_users, max_concurrent_at
```

### 6.6.2 常用排查 SQL（复制到 phpMyAdmin 的 SQL 面板执行）

看表行数（快速判断是否“没数据”）：

```sql
SELECT 'community_posts' AS t, COUNT(*) AS c FROM community_posts
UNION ALL SELECT 'community_replies', COUNT(*) FROM community_replies
UNION ALL SELECT 'knowledge_articles', COUNT(*) FROM knowledge_articles
UNION ALL SELECT 'user_accounts', COUNT(*) FROM user_accounts
UNION ALL SELECT 'user_favorites', COUNT(*) FROM user_favorites;
```

查看最近 10 条帖子/文章：

```sql
SELECT id, title, author, created_at, views, likes FROM community_posts ORDER BY id DESC LIMIT 10;
SELECT id, title, author, created_at, views, likes FROM knowledge_articles ORDER BY id DESC LIMIT 10;
```

查看某用户收藏（把 1 改成用户 id）：

```sql
SELECT id, user_id_fk, target_type, target_id, created_at
FROM user_favorites
WHERE user_id_fk = 1
ORDER BY id DESC
LIMIT 50;
```

查看管理员账号：

```sql
SELECT id, email, name, is_admin, created_at, last_seen_at
FROM user_accounts
ORDER BY id DESC
LIMIT 20;
```

---

## 七、常见问题与排查

### Q1：后端报 MySQL 连接失败（如 WinError 10061）

- **原因**：MySQL 未启动或端口/账号错误。
- **排查**：确认 XAMPP 中 MySQL 已 Start；检查 `backend/.env` 中 `MYSQL_HOST`、`MYSQL_PORT`、`MYSQL_USER`、`MYSQL_PASSWORD`、`MYSQL_DB` 与当前环境一致。

### Q2：RAG 报错找不到 index.faiss / 加载失败

- **原因**：未构建向量库或路径错误。
- **排查**：
  1. 在 `interview_robot` 下执行 `python build_db.py`，确认生成 `faiss_index_nested/index.faiss`。
  2. 检查 `.env` 中 `RAG_INDEX_PATH`、`RAG_EMBEDDINGS_MODEL_PATH` 是否指向正确目录（支持相对路径，相对 `backend`）。
  3. Windows 下若路径含中文仍报错，可设置 `RAG_ASCII_ALIAS_ROOT=C:\rag_cache` 等纯英文路径后重启后端。

### Q3：大模型/LLM 报错 missing key 或 SiliconFlow 未就绪

- **原因**：未配置 `SILICONFLOW_API_KEY` 或未正确加载 `.env`。
- **解决**：确保 `backend/.env` 存在且包含有效的 `SILICONFLOW_API_KEY`；重启后端使配置生效。

### Q4：数字人页面提示缺少鉴权参数

- **原因**：前端未配置讯飞数字人相关环境变量。
- **解决**：在 `MIRA/.env` 中配置 `VITE_AVATAR_APP_ID`、`VITE_AVATAR_API_KEY`、`VITE_AVATAR_API_SECRET`、`VITE_AVATAR_SCENE_ID` 等（以及 `VITE_AVATAR_SERVER_URL` 如需要）；修改后需重新执行 `npm run dev`。

### Q5：前端请求后端 404 或跨域

- **原因**：前端请求的 API 地址与后端实际地址不一致，或未配置 CORS。
- **解决**：确认 `MIRA/.env` 中 `VITE_API_BASE` 为 `http://127.0.0.1:8000/api`（或当前后端地址）；后端已对 `/api/*` 配置 CORS，一般无需再改。

### Q5.1：成长轨迹页面提示 Failed to fetch / 控制台显示 CORS

多数情况下并不是“真正的跨域”，而是 **后端接口 500** 导致浏览器表现为 `net::ERR_FAILED` 或 CORS 提示。

- **排查步骤**：
  - 先看后端终端是否有异常堆栈；
  - 常见错误之一：SQLAlchemy `case` 写法不正确（把 `case` 写成 `func.case(... else_=0)` 会触发 `unexpected keyword argument 'else_'`）。
- **解决**：
  - 修复代码后 **彻底重启后端**（停止 `python run.py` 再启动），确保新代码生效；
  - 刷新前端页面重试。

### Q5.2：成长轨迹“周/月/季”切换无变化

- **原因**：后端 `days` 仅返回固定窗口；或前端按钮未正确触发切换。
- **说明**：
  - 文档口径：周/月份/季 = 7/30/90 天；
  - 当前接口通过 `days` 控制窗口：`/api/growth/trajectory?days=90` 才会返回 90 天序列。
- **解决**：确认前端请求带了对应 `days`，并确保后端已重启加载最新逻辑。

### Q6：社区/题库页面无数据

- **原因**：数据库表为空或接口未连上。
- **解决**：先执行 `python -m scripts.seed_community_knowledge` 写入种子数据；确认后端已启动且前端 `VITE_API_BASE` 正确。

### Q6.1：为什么我在社区发帖/回复/点赞了，刷新后没了？

- **原因**：当前版本的“发布帖子 / 回复 / 点赞 / 关注 / 题库评论”多为**前端本地模拟**，用于 UI 演示与交互验证；后端尚未提供对应写入接口。
- **说明**：
  - 后端目前对内容模块提供：社区/题库的**读取接口**、**浏览量自增**、**热点推荐**、以及**收藏的增删查**。
  - 你刷新页面后，列表会重新以 `GET /api/content/community/posts` / `GET /api/content/knowledge/articles` 的数据库数据为准，因此本地新增内容不会出现。
- **如果要持久化**：需要后端新增发帖/回帖/点赞接口 + 数据表/鉴权，再让前端改为调用这些接口。

### Q7：日志过多，想减少输出

- 在 `backend/.env` 中设置：`LOG_LEVEL=WARNING` 或 `INFO`；若项目支持 `QUIET_LOGS=1`，可一并开启。

### Q9：前端 `npm run build` 报错 `Missing "./preload-helper" export in "vite" package`

- **现象**：生产构建时报 `Missing "./preload-helper" export in "vite" package`，但 `npm run dev` 正常。
- **原因**：通常是 **Vite 版本与某些依赖/插件的深度导入路径不兼容**，或你的 **Node.js 版本过新但项目 Vite 过旧** 导致解析 exports 失败。
- **建议处理**（按优先级）：
  1. **优先使用开发模式演示/联调**：`npm run dev`（比赛/答辩通常足够）。
  2. 若确需 `build`：统一升级 Vite 相关依赖到兼容组（例如 Vite 5/6/7/8 + 对应版本 `@vitejs/plugin-vue`），然后删除 `node_modules` 与 lockfile 后重新 `npm install`。
  3. 若是某个依赖包触发深度导入：定位报错栈中对应包名，按其文档选择与当前 Vite 兼容的版本。

### Q8：能打开 `/admin` 却提示无权，或一直进入 `/admin/forbidden`

- **原因**：当前登录账号在数据库中 **`is_admin` 不为 1**，或前端缓存的 user 信息未更新。
- **解决**：用 **§4.3.3** 的 SQL 为该邮箱设置 `is_admin=1`；退出并重新登录，或清掉本站点本地/会话存储后重登；确认 `GET /api/auth/me`（或项目实际使用的 me 接口）返回的 `is_admin` 为 `true`。

---

## 八、生产/部署简要说明

- **后端**：使用 Gunicorn/uWSGI 等 WSGI 容器运行 `app`，并配置 Nginx 反向代理与 HTTPS；将 `FLASK_ENV=production`，关闭 Debug。
- **前端**：执行 `npm run build`，将 `dist/` 部署到 Nginx 或静态托管，API 请求通过 Nginx 代理到后端或直接使用后端公网地址（需配置 `VITE_API_BASE`）。
- **数据库**：生产环境使用独立 MySQL，并做好备份与权限控制；敏感信息（API Key、数据库密码等）仅放在服务器环境变量或密钥管理中，不要提交到代码库。
- **管理员监管台**：生产环境**不要使用** `ensure_dev_admin.py` 默认账号密码；仅向可信账号设置 `is_admin=1`，并限制 `/admin` 访问来源（如内网、VPN、IP 白名单或 Nginx 鉴权）；按需调整 **`ADMIN_CONCURRENT_RING_CAP`**、**`ACTIVITY_TTL_SEC`** 以匹配实际规模。

---

以上为 MIRA 服创项目的**详细项目说明与运行指南**。若目录或端口与你的实际环境不同，请以你本机路径与配置为准，对应替换文档中的路径与端口即可。
