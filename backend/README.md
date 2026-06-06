# backend（Flask + MySQL + RAG + 评分）

## 运行前提

- Python 3.10+（建议用 venv）
- MySQL 已安装并创建数据库（默认库名 `fu_chuang`）
- `interview_robot` 已构建好 FAISS 向量库（见下）

## 1) 安装依赖

在 `E:\服创\backend`：

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## 2) 配置环境变量

复制并修改：

- `backend/.env.example` → `backend/.env`

重要变量：

- `SILICONFLOW_API_KEY`：硅基流动 API Key（不要提交到代码里）
- `SILICONFLOW_BASE_URL`：默认 `https://api.siliconflow.cn/v1`
- `SILICONFLOW_MODEL`：默认 `deepseek-ai/DeepSeek-V3.2`
- `MYSQL_*`：MySQL 连接信息
- `RAG_INDEX_PATH` / `RAG_EMBEDDINGS_MODEL_PATH`：默认指向 `../interview_robot/...`

## 3) 首次构建 RAG 向量库（如未构建）

在 `E:\服创\interview_robot`：

```bash
python build_db.py
```

完成后会生成：`interview_robot/faiss_index_nested/`

## 4) 启动后端

在 `E:\服创\backend`：

```bash
python run.py
```

默认端口：`8000`

健康检查：

- `GET /api/health`

接口：

- `POST /api/interview/chat`
  - body: `{ "messages": [ { "role": "user|assistant|system", "content": "..." }, ... ] }`
  - resp: `{ "reply": "...", "sources": [{source, snippet}], "model": "..." }`
- `POST /api/evaluation/score`
  - body: `{ "transcript": [...], "job": "..." }`
  - resp: `{ "total": 0-100, "dimensions": {...}, "reasoning": "...", "model": "..." }`
- `POST /api/knowledge/upload`
  - form-data: `file=<pdf/docx/md/txt/json>`
  - resp: `{ "ok": true, "added_chunks": number, "index_dir": "..." }`
- `GET /api/status`
  - resp: `{ "rag": { loaded, index_dir, embeddings_model_path, vectors } }`

## 5) 导入专项训练题库（Markdown -> MySQL）

题库来源：`backend/专项训练/*.md`（你只需要维护这些 md）。

在 `backend` 目录执行：

```bash
python scripts/import_practice_bank_from_training_md.py
```

可选环境变量：

- `PRACTICE_TRAINING_DRY_RUN=1`：只解析与统计，不写入数据库
- `PRACTICE_TRAINING_FULL_SYNC=1`：全量同步（会删除数据库中 `source_name='专项训练'` 且不再存在于 md 的题）
- `PRACTICE_TRAINING_LIMIT_FILES=10`：限制导入的文件数量（联调用）

## 监管控制台（管理员）

管理员**没有单独登录页**：与普通用户一样在 MIRA **登录页**（`/login`）输入邮箱、密码、图灵验证后登录；若该账号在库里 `is_admin = 1`，再访问 **`/admin`** 即可进入监管台。

### 一键创建测试管理员（推荐本地开发）

在 `backend` 目录执行（需已配置 `.env` 且数据库可用，与启动 `run.py` 相同）：

```bash
python scripts/ensure_dev_admin.py
```

执行成功后会得到固定测试账号：

- **邮箱**：`admin@mira.local`
- **密码**：`Admin123456`

然后在浏览器打开 MIRA 登录页，用以上账号登录，再访问 `http://localhost:3000/admin`（端口以你前端为准）。

> 该账号仅用于开发自测，**切勿在生产环境使用默认密码**。

### 授予管理员（已有账号时）

在数据库中执行（将邮箱换成你的账号）：

```sql
UPDATE user_accounts SET is_admin = 1 WHERE email = 'you@example.com';
```

MySQL 若尚无 `is_admin` / `last_seen_at` 列，可执行：

```sql
ALTER TABLE user_accounts ADD COLUMN is_admin TINYINT(1) NOT NULL DEFAULT 0;
ALTER TABLE user_accounts ADD COLUMN last_seen_at DATETIME NULL;
```

（若 `AUTO_CREATE_TABLES=1`，新表与列会在启动时尽量自动创建/补齐。）

### 并发指标含义

- **当前并发**：最近 `ACTIVITY_TTL_SEC` 秒（默认 120）内，至少发起过一次带登录态 API 请求的**去重用户数**。
- **历史最高并发**：上述「当前并发」曾达到过的最大值，持久化在表 `platform_metrics`（id=1）。
- **监管台环图「参考上限」**：由环境变量 **`ADMIN_CONCURRENT_RING_CAP`** 控制（默认 **500**），表示你预期单机/单实例在 activity 窗口内大致能承载的**去重登录用户数**刻度；实际人数超过该值时，环图会自动以「当前值、历史峰值」为下限放大刻度。大型部署可改为 `2000` 等，与 `GET /api/admin/overview` 返回的 `concurrent_reference_max` 一致。
- 前端登录后每 60 秒会调用 `POST /api/activity/ping`，便于「挂着页面」时仍计入活跃；所有带 Bearer 的 `/api/*` 请求也会刷新内存活跃时间。

### 管理员接口（均需 `Authorization: Bearer`，且用户 `is_admin=1`）

- `GET /api/admin/overview`
- `GET /api/admin/metrics/daily?days=7`
- `GET /api/admin/users?page=1&page_size=20`
- `GET /api/admin/system`
- `GET /api/admin/events?limit=50`
- `POST /api/admin/events/log`（可选，记一条平台事件）

### 前端入口

MIRA 站点路径：`/admin`（非管理员会进入 `/admin/forbidden`）。

