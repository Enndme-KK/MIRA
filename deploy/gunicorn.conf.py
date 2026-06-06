# Gunicorn 配置文件
# 后端在 127.0.0.1:8000 运行，由 Nginx 反向代理

bind = "127.0.0.1:8000"
workers = 4
worker_class = "sync"
worker_connections = 1000
keepalive = 5
timeout = 120

# 日志
accesslog = "/var/log/mira/gunicorn-access.log"
errorlog = "/var/log/mira/gunicorn-error.log"
loglevel = "info"

# 进程管理
pidfile = "/var/run/mira/gunicorn.pid"
daemon = False
