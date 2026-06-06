#!/bin/bash
# ======================================
# MIRA IP部署脚本（端口5656，无域名）
# 在 Ubuntu 服务器上以 root 执行
# ======================================
set -e

red() { echo -e "\033[31m$*\033[0m"; }
green() { echo -e "\033[32m$*\033[0m"; }
yellow() { echo -e "\033[33m$*\033[0m"; }

PROJECT_DIR="/opt/mira"

green "[1/5] 安装系统依赖..."
apt-get update
apt-get install -y python3 python3-venv python3-pip nginx mysql-server curl

green "[2/5] 配置 MySQL..."
systemctl start mysql
systemctl enable mysql

DB_PASS_FILE="/root/.mira_db_pass"
if [ -f "$DB_PASS_FILE" ]; then
    DB_PASS=$(cat "$DB_PASS_FILE")
else
    DB_PASS=$(openssl rand -base64 18 | tr -dc 'a-zA-Z0-9' | head -c 16)
    echo "$DB_PASS" > "$DB_PASS_FILE"
    chmod 600 "$DB_PASS_FILE"
fi

mysql -u root -e "CREATE DATABASE IF NOT EXISTS fu_chuang CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;" 2>/dev/null || true
mysql -u root -e "CREATE USER IF NOT EXISTS 'mira'@'localhost' IDENTIFIED BY '${DB_PASS}';" 2>/dev/null || true
mysql -u root -e "GRANT ALL PRIVILEGES ON fu_chuang.* TO 'mira'@'localhost'; FLUSH PRIVILEGES;" 2>/dev/null || true

yellow "数据库密码: ${DB_PASS} (保存在 ${DB_PASS_FILE})"

green "[3/5] 安装 Python 依赖..."
cd "$PROJECT_DIR/backend"
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install gunicorn
pip install -r requirements.txt
pip install opencv-python-headless mediapipe ultralytics reportlab 2>/dev/null || true

green "[4/5] 配置环境变量..."
if [ ! -f "$PROJECT_DIR/backend/.env" ]; then
    cp "$PROJECT_DIR/backend/.env.example" "$PROJECT_DIR/backend/.env"
fi
# 写入生产配置
cat > "$PROJECT_DIR/backend/.env" << EOF
FLASK_ENV=production
BACKEND_HOST=127.0.0.1
BACKEND_PORT=8000
AUTH_SECRET_KEY=$(openssl rand -base64 48 | tr -d '\n')
CORS_ORIGINS=*

MYSQL_HOST=127.0.0.1
MYSQL_PORT=3306
MYSQL_USER=mira
MYSQL_PASSWORD=${DB_PASS}
MYSQL_DB=fu_chuang

AUTO_CREATE_TABLES=1
DB_FALLBACK_TO_SQLITE=0

SILICONFLOW_API_KEY=${SILICONFLOW_API_KEY:-}
SILICONFLOW_BASE_URL=https://api.siliconflow.cn/v1
SILICONFLOW_MODEL=deepseek-ai/DeepSeek-V3.2

CHUNFENG_BASE_URL=https://chunfeng.mentalout.top/v1
CHUNFENG_MODEL=gpt-5.4
CHUNFENG_API_KEY=${CHUNFENG_API_KEY:-}

RAG_INDEX_PATH=../interview_robot/faiss_index_nested
RAG_EMBEDDINGS_MODEL_PATH=../interview_robot/model/text2vec-base-chinese
RAG_NOTES_DIR=../interview_robot/notes
RAG_OPTIONAL=1

RTASR_APP_ID=${RTASR_APP_ID:-}
RTASR_API_KEY=${RTASR_API_KEY:-}
RTASR_BASE_WS_URL=wss://rtasr.xfyun.cn/v1/ws

ALIYUN_ACCESS_KEY_ID=${ALIYUN_ACCESS_KEY_ID:-}
ALIYUN_ACCESS_KEY_SECRET=${ALIYUN_ACCESS_KEY_SECRET:-}
ALIYUN_NLS_APP_KEY=${ALIYUN_NLS_APP_KEY:-}
ALIYUN_NLS_REGION_ID=cn-shanghai
ALIYUN_NLS_META_DOMAIN=nls-meta.cn-shanghai.aliyuncs.com
ALIYUN_NLS_API_VERSION=2019-02-28
ALIYUN_NLS_WS_URL=wss://nls-gateway-cn-shanghai.aliyuncs.com/ws/v1
ALIYUN_NLS_TEMP_TOKEN=${ALIYUN_NLS_TEMP_TOKEN:-}

QUIET_LOGS=1
LOG_LEVEL=INFO
EOF

green "[5/5] 配置 Nginx 并启动服务..."
cp "$PROJECT_DIR/deploy/nginx-mira-ip.conf" /etc/nginx/sites-available/mira
rm -f /etc/nginx/sites-enabled/default
ln -sf /etc/nginx/sites-available/mira /etc/nginx/sites-enabled/mira
nginx -t && systemctl restart nginx && systemctl enable nginx

# Gunicorn 服务
cat > /etc/systemd/system/mira-backend.service << 'UNIT'
[Unit]
Description=MIRA Backend
After=network.target

[Service]
Type=simple
User=root
WorkingDirectory=/opt/mira/backend
Environment="PATH=/opt/mira/backend/venv/bin"
ExecStart=/opt/mira/backend/venv/bin/gunicorn -w 2 -b 127.0.0.1:8000 --timeout 120 --access-logfile /var/log/mira-access.log --error-logfile /var/log/mira-error.log run:app
Restart=on-failure
RestartSec=5

[Install]
WantedBy=multi-user.target
UNIT

mkdir -p /var/log/mira
systemctl daemon-reload
systemctl enable mira-backend
systemctl restart mira-backend

green "=========================================="
green "  部署完成！"
green "=========================================="
echo ""
echo "访问地址: http://101.42.26.248:5656"
echo ""
echo "服务管理:"
echo "  systemctl status mira-backend  # 查看后端状态"
echo "  systemctl restart mira-backend # 重启后端"
echo "  journalctl -u mira-backend -f # 查看后端日志"
echo "  systemctl status nginx         # 查看 Nginx 状态"
echo ""
echo "数据库密码: ${DB_PASS}"
