#!/bin/bash
# ======================================
# 本地打包脚本（在项目根目录执行）
# 将需要部署的文件打包到 deploy/mira-server.tar.gz
# ======================================
set -e

echo "=== MIRA 部署打包 ==="

# 1. 构建前端（使用生产环境变量）
echo "[1/3] 构建前端..."
cd MIRA
npm install
npm run build -- --mode production
cd ..

# 2. 打包
echo "[2/3] 打包部署文件..."
tar -czf deploy/mira-server.tar.gz \
    --exclude='__pycache__' \
    --exclude='*.pyc' \
    --exclude='.venv' \
    --exclude='venv' \
    --exclude='node_modules' \
    --exclude='.cache' \
    --exclude='backend/.env' \
    --exclude='backend/data/*.db' \
    --exclude='MIRA/.env' \
    --exclude='*.log' \
    MIRA/dist \
    backend \
    interview_robot \
    avatar-sdk-web_demo \
    deploy/setup-server-ip.sh \
    deploy/nginx-mira-ip.conf

echo "[3/3] 打包完成: deploy/mira-server.tar.gz"
echo ""
echo "下一步："
echo "  1. 将 deploy/mira-server.tar.gz 上传到服务器 /opt/ 目录"
echo "     scp deploy/mira-server.tar.gz root@101.42.26.248:/opt/"
echo "  2. SSH 登录服务器执行安装脚本"
echo "     ssh root@101.42.26.248"
echo "     cd /opt && tar -xzf mira-server.tar.gz && bash deploy/setup-server-ip.sh"
