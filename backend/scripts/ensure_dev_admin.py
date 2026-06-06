"""
创建或更新本地开发用管理员账号（固定邮箱/密码，仅用于开发自测）。

在 backend 目录执行：
    python scripts/ensure_dev_admin.py

依赖：已配置好 .env 且数据库可连（与 run.py 相同）。
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from dotenv import load_dotenv

load_dotenv(dotenv_path=ROOT / ".env", override=True)

from werkzeug.security import generate_password_hash

from app.core.app_factory import create_app
from app.db.models import UserAccount
from app.db.session import create_script_session

# 本地测试用，切勿用于生产环境
DEV_ADMIN_EMAIL = "admin@mira.local"
DEV_ADMIN_PASSWORD = "Admin123456"
DEV_ADMIN_NAME = "测试管理员"


def main() -> None:
    create_app(run_warmup=False)
    db = create_script_session()
    try:
        user = db.query(UserAccount).filter(UserAccount.email == DEV_ADMIN_EMAIL).one_or_none()
        pwd_hash = generate_password_hash(DEV_ADMIN_PASSWORD)
        if user is None:
            user = UserAccount(
                email=DEV_ADMIN_EMAIL,
                name=DEV_ADMIN_NAME,
                password_hash=pwd_hash,
                avatar="/src/assets/images/user.png",
                is_admin=True,
            )
            db.add(user)
            db.commit()
            print(f"[ok] 已创建管理员\n  邮箱: {DEV_ADMIN_EMAIL}\n  密码: {DEV_ADMIN_PASSWORD}")
        else:
            user.is_admin = True
            user.password_hash = pwd_hash
            user.name = DEV_ADMIN_NAME
            db.commit()
            print(f"[ok] 已设为管理员并重置密码\n  邮箱: {DEV_ADMIN_EMAIL}\n  密码: {DEV_ADMIN_PASSWORD}")
        print("\n登录步骤: 打开 MIRA 登录页 -> 输入上述邮箱密码 -> 图灵验证 -> 登录 -> 浏览器访问 /admin")
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    main()
