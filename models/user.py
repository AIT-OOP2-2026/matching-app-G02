from peewee import Model, CharField
from .db import db

# 性別の選択肢(画面と登録処理で共通して使う)
GENDERS = ['男性', '女性', 'その他']


class User(Model):
    # ID は peewee が自動で付ける(id 列)ので書かなくてよい
    name = CharField()      # 名前
    gender = CharField()    # 性別(GENDERSのいずれか)

    class Meta:
        database = db