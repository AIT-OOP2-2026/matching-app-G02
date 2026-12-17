from peewee import SqliteDatabase
from .db import db
from .user import User
from .profile import Profile
from .lifestyle import Lifestyle
from .like import Like

# モデルのリストを定義しておくと、後でまとめて登録しやすくなります
MODELS = [
    User,
    Profile,
    Lifestyle,
    Like,
]

# データベースの初期化関数
def initialize_database():
    db.connect()
    db.create_tables(MODELS, safe=True)
    db.close()