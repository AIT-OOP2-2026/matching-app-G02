from peewee import Model, ForeignKeyField, IntegerField, FloatField
from .db import db
from .user import User

# 画面のプルダウンに出す選択肢(登録時の入力チェックにも使う)
AGE_OPTIONS = list(range(18, 81))                     # 年齢 18〜80
HEIGHT_OPTIONS = list(range(130, 211))                # 身長 130〜210(cm)
WEIGHT_OPTIONS = list(range(30, 151))                 # 体重 30〜150(kg)
DEVIATION_OPTIONS = [n / 2 for n in range(60, 151)]   # 偏差値 30.0〜75.0(0.5刻み)

# 年収の区分: (区分の下限[万円], 画面に出す文字)
INCOME_RANGES = [
    (0, '0万円〜200万円'),
    (200, '200万円〜300万円'),
    (300, '300万円〜400万円'),
    (400, '400万円〜500万円'),
    (500, '500万円〜600万円'),
    (600, '600万円〜800万円'),
    (800, '800万円〜1000万円'),
    (1000, '1000万円〜1500万円'),
    (1500, '1500万円以上'),
]
INCOME_LABELS = dict(INCOME_RANGES)


# ユーザーの数値プロフィール(1ユーザーにつき1件)
class Profile(Model):
    user = ForeignKeyField(User, column_name='user_id', unique=True,
                           backref='profiles', on_delete='CASCADE')
    age = IntegerField()               # 年齢
    height = IntegerField()            # 身長(cm)
    weight = IntegerField()            # 体重(kg)
    annual_income = IntegerField()     # 年収の区分の下限(万円)
    deviation_score = FloatField()     # 偏差値

    class Meta:
        database = db
        table_name = 'profiles'

    @property
    def income_label(self):
        """年収の区分を「300万円〜400万円」のような文字で返す。"""
        return INCOME_LABELS.get(self.annual_income, '-')