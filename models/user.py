from peewee import Model, AutoField, CharField
from .db import db

# 性別の選択肢(画面と登録処理で共通して使う)
GENDERS = ['男性', '女性', 'その他']


# ユーザー基本情報
class User(Model):
    user_id = AutoField()   # ユーザーID
    name = CharField()      # 名前
    gender = CharField()    # 性別

    class Meta:
        database = db
        table_name = 'users'