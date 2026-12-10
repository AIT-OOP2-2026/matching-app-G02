from peewee import Model, ForeignKeyField, BooleanField
from .db import db
from .user import User


# 生活習慣情報（README 5章）
# ※一覧表示の動作確認用の仮モデル。登録担当のモデルができたら置き換える。
class Lifestyle(Model):
    # user_id を主キー兼外部キーにする（1ユーザーにつき1件）
    user = ForeignKeyField(User, primary_key=True, column_name='user_id',
                           backref='lifestyles', on_delete='CASCADE')
    smoking = BooleanField()    # 喫煙 True=する / False=しない
    drinking = BooleanField()   # 飲酒 True=する / False=しない

    class Meta:
        database = db
        table_name = 'lifestyles'
