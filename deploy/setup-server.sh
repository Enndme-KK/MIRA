#!/bin/bash
# ======================================
# MIRA 服务器初始化与部署脚本
# 在 Ubuntu 服务器上以 root 身份执行
# ======================================

set -e

PROJECT_DIR="/opt/mira"
DOMAIN="www.mirafalcons.site"
DB_NAME="fu_chuang"
DB_USER="mira"

# 颜色输出
red() { echo -e "\033[31m$*\033[0m"; }
green() { echo -e "\033[32m$*\033[0m"; }
yellow() { echo -e "\033[33m$*\033[0m"; }

# ======================================
# 0. 检查 root
# ======================================
if [ "$EUID" -ne 0 ]; then
    red "请使用 root 权限运行此脚本: sudo bash deploy/setup-server.sh"
    exit 1
fi

# ======================================
# 1. 安装系统依赖
# ======================================
green "[1/10] 安装系统依赖..."
apt-get update
apt-get install -y \
    software-properties-common \
    curl wget git \
    nginx \
    mysql-server \
    build-essential libssl-dev zlib1g-dev \
    libbz2-dev libreadline-dev libsqlite3-dev \
    libncursesw5-dev xz-utils tk-dev libxml2-dev libxmlsec1-dev libffi-dev liblzma-dev

# ======================================
# 2. 安装 Python 3.11
# ======================================
green "[2/10] 安装 Python 3.11..."
if ! command -v python3.11 &> /dev/null; then
    add-apt-repository -y ppa:deadsnakes/ppa
    apt-get update
    apt-get install -y python3.11 python3.11-venv python3.11-dev python3.11-distutils
fi
python3.11 --version

# ======================================
# 3. 配置 MySQL
# ======================================
green "[3/10] 配置 MySQL..."

# 启动 MySQL
systemctl start mysql
systemctl enable mysql

# 生成随机数据库密码（如果还没设置）
DB_PASS_FILE="/root/.mira_db_pass"
if [ -f "$DB_PASS_FILE" ]; then
    DB_PASS=$(cat "$DB_PASS_FILE")
else
    DB_PASS=$(openssl rand -base64 24 | tr -dc 'a-zA-Z0-9' | head -c 20)
    echo "$DB_PASS" > "$DB_PASS_FILE"
    chmod 600 "$DB_PASS_FILE"
fi

# 创建数据库和用户（如果尚不存在）
mysql -u root -e "CREATE DATABASE IF NOT EXISTS ${DB_NAME} CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
mysql -u root -e "CREATE USER IF NOT EXISTS '${DB_USER}'@'localhost' IDENTIFIED BY '${DB_PASS}';"
mysql -u root -e "GRANT ALL PRIVILEGES ON ${DB_NAME}.* TO '${DB_USER}'@'localhost';"
mysql -u root -e "FLUSH PRIVILEGES;"

green "MySQL 数据库已创建: ${DB_NAME}"
yellow "数据库密码保存在: ${DB_PASS_FILE}"
yellow "密码: ${DB_PASS}"

# ======================================
# 4. 创建项目目录
# ======================================
green "[4/10] 创建项目目录..."
mkdir -p /var/log/mira
mkdir -p /var/run/mira
mkdir -p /etc/ssl/mira

# 如果当前脚本是从打包文件解压出来的，代码已经在 /opt/ 下
# 我们需要把代码整理到 /opt/mira/
if [ ! -d "$PROJECT_DIR/backend" ]; then
    # 假设代码在当前目录
    if [ -d "backend" ]; then
        mv . "$PROJECT_DIR/" 2>/dev/null || cp -r . "$PROJECT_DIR/"
    else
        red "错误：找不到 backend 目录。请确保项目代码已解压到正确位置。"
        exit 1
    fi
fi

# ======================================
# 5. 配置后端环境变量
# ======================================
green "[5/10] 配置后端环境变量..."

ENV_FILE="$PROJECT_DIR/backend/.env"
if [ ! -f "$ENV_FILE" ]; then
    cp "$PROJECT_DIR/backend/.env.production" "$ENV_FILE"
    
    # 自动填充数据库密码
    sed -i "s/please-change-me/${DB_PASS}/g" "$ENV_FILE"

    # 生成随机认证密钥
    AUTH_SECRET=$(openssl rand -base64 48 | tr -d '\n')
    sed -i "s/please-change-to-a-random-secret-with-at-least-32-chars/${AUTH_SECRET}/g" "$ENV_FILE"
    
    yellow "=========================================="
    yellow "请编辑后端配置文件，填入真实的 API 密钥："
    yellow "  ${ENV_FILE}"
    yellow "必须修改的项："
    yellow "  - SILICONFLOW_API_KEY"
    yellow "  - CHUNFENG_API_KEY（如使用）"
    yellow "  - 其他第三方服务密钥（RTASR、阿里云等）"
    yellow "=========================================="
fi

# ======================================
# 6. 安装 Python 虚拟环境与依赖
# ======================================
green "[6/10] 安装 Python 依赖..."
cd "$PROJECT_DIR/backend"
python3.11 -m venv venv
source venv/bin/activate
pip install --upgrade pip setuptools wheel
pip install gunicorn
pip install -r requirements.txt

# 确保 emotion model 等依赖也安装（如果有requirements以外的）
pip install opencv-python mediapipe ultralytics reportlab || true

# ======================================
# 7. 构建 RAG 向量库（如果尚不存在）
# ======================================
green "[7/10] 检查 RAG 向量库..."
if [ ! -d "$PROJECT_DIR/interview_robot/faiss_index_nested" ] || [ ! -f "$PROJECT_DIR/interview_robot/faiss_index_nested/index.faiss" ]; then
    yellow "RAG 向量库不存在，正在构建..."
    cd "$PROJECT_DIR/interview_robot"
    # 确保模型目录存在
    mkdir -p model
    # 尝试构建（如果 embedding 模型已存在）
    python build_db.py || yellow "RAG 构建失败，请手动检查 model/text2vec-base-chinese 是否存在"
else
    green "RAG 向量库已存在"
fi

# ======================================
# 8. 配置 Nginx
# ======================================
green "[8/10] 配置 Nginx..."
cp "$PROJECT_DIR/deploy/nginx-mira.conf" /etc/nginx/sites-available/mira

# 删除默认站点（可选）
rm -f /etc/nginx/sites-enabled/default

# 启用 mira 站点
ln -sf /etc/nginx/sites-available/mira /etc/nginx/sites-enabled/mira

# 测试配置
nginx -t
systemctl restart nginx
systemctl enable nginx

# ======================================
# 9. 配置 Systemd 服务
# ======================================
green "[9/10] 配置后端服务..."
cp "$PROJECT_DIR/deploy/mira-backend.service" /etc/systemd/system/
cp "$PROJECT_DIR/deploy/gunicorn.conf.py" "$PROJECT_DIR/deploy/"

# 创建日志目录并设置权限
mkdir -p /var/log/mira /var/run/mira
chown -R www-data:www-data /var/log/mira /var/run/mira
chown -R www-data:www-data "$PROJECT_DIR"

systemctl daemon-reload
systemctl enable mira-backend

# ======================================
# 10. 配置 SSL 证书
# ======================================
green "[10/10] 配置 SSL 证书..."

CERT_DIR="/etc/ssl/mira"
FULLCHAIN_PATH="${CERT_DIR}/fullchain.pem"
PRIVKEY_PATH="${CERT_DIR}/privkey.pem"

if [ ! -f "$FULLCHAIN_PATH" ] || [ ! -f "$PRIVKEY_PATH" ]; then
    yellow "请先把你的证书和私钥上传到服务器："
    yellow "  证书: ${FULLCHAIN_PATH}"
    yellow "  私钥: ${PRIVKEY_PATH}"
    yellow "可参考："
    yellow "  install -d -m 700 ${CERT_DIR}"
    yellow "  install -m 644 /path/to/your_fullchain.pem ${FULLCHAIN_PATH}"
    yellow "  install -m 600 /path/to/your_privkey.pem ${PRIVKEY_PATH}"
else
    chmod 644 "$FULLCHAIN_PATH"
    chmod 600 "$PRIVKEY_PATH"
    chown root:root "$FULLCHAIN_PATH" "$PRIVKEY_PATH"
    green "检测到现有证书和私钥，已设置权限。"
fi

# 确保域名解析已生效（简单检查）
yellow "请确保域名 ${DOMAIN} 已解析到本服务器 IP (101.42.26.248)"
yellow "如果尚未解析，请先去 DNS 控制台添加 A 记录"

# ======================================
# 完成
# ======================================
green "=========================================="
green "    MIRA 服务器部署初始化完成！"
green "=========================================="
echo ""
echo "重要后续步骤："
echo "  1. 如尚未放置证书，请上传："
echo "     - ${FULLCHAIN_PATH}"
echo "     - ${PRIVKEY_PATH}"
echo "  2. 编辑后端配置：vim ${ENV_FILE}"
echo "     - 填入 SILICONFLOW_API_KEY 等真实密钥"
echo "     - 检查数据库、CORS、RAG 等配置项"
echo ""
echo "  3. 导入专项训练题库（如需）："
echo "     cd ${PROJECT_DIR}/backend"
echo "     source venv/bin/activate"
echo "     python scripts/import_practice_bank_from_training_md.py"
echo ""
echo "  4. 启动后端服务："
echo "     systemctl start mira-backend"
echo ""
echo "  5. 查看服务状态："
echo "     systemctl status mira-backend"
echo "     journalctl -u mira-backend -f"
echo ""
echo "  6. 查看 Nginx 日志："
echo "     tail -f /var/log/nginx/error.log"
echo ""
echo "访问地址："
echo "  HTTP:  http://${DOMAIN}"
echo "  HTTPS: https://${DOMAIN}"
