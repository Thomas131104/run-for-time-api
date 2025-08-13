from flask import Flask
import json
import os

from .resource.main_resource import main_app
from .resource.member_resource import member_app


from app.extensions import db, cache, migrate



def create_app():
    app = Flask(__name__)

    # Load config từ file
    config_path = os.path.join(os.path.dirname(__file__), "..", "config", "config.json")
    with open(config_path, encoding="utf-8") as f:
        config_data = json.load(f)


    # Cấu hình Flask cơ bản
    app.config.update(config_data.get("FLASK", {}))


    # Cấu hình Database
    database_config = config_data.get("DATABASE", {})
    if "DATABASE_URI" in database_config:
        app.config["SQLALCHEMY_DATABASE_URI"] = database_config["DATABASE_URI"]
        app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False


    # Cấu hình Cache
    cache_config = config_data.get("CACHE", {})
    if "CACHE_TYPE" in cache_config:
        app.config["CACHE_TYPE"] = cache_config["CACHE_TYPE"]


    # Tùy key Redis URI có thể khác nhau tuỳ thư viện, ví dụ flask-caching dùng CACHE_REDIS_URL
    if "CACHE_URI" in cache_config:
        app.config["CACHE_REDIS_URL"] = cache_config["CACHE_URI"]


    # Khởi tạo các extension
    db.init_app(app)
    cache.init_app(app)
    migrate.init_app(app, db)


    # Đăng ký blueprint
    app.register_blueprint(main_app)
    app.register_blueprint(member_app)


    return app
