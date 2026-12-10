from peewee import Model, AutoField, CharField
from .db import db


# ユーザー基本情報（README 3章）
# ※一覧表示の動作確認用の仮モデル。登録担当のモデルができたら置き換える。
class User(Model):
    user_id = AutoField()   # ユーザーID（主キー）
    name = CharField()      # 名前
    gender = CharField()    # 性別

    class Meta:
        database = db
        table_name = 'users'
