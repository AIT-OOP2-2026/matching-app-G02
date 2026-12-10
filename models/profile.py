from peewee import Model, ForeignKeyField, FloatField, IntegerField
from .db import db
from .user import User


# プロフィール情報（README 4章）
# ※一覧表示の動作確認用の仮モデル。登録担当のモデルができたら置き換える。
class Profile(Model):
    # user_id を主キー兼外部キーにする（1ユーザーにつき1件）
    user = ForeignKeyField(User, primary_key=True, column_name='user_id',
                           backref='profiles', on_delete='CASCADE')
    height = FloatField()             # 身長 (cm)
    weight = FloatField()             # 体重 (kg)
    age = IntegerField()              # 年齢 (歳)
    annual_income = IntegerField()    # 年収 (円)
    deviation_score = FloatField()    # 偏差値

    class Meta:
        database = db
        table_name = 'profiles'
