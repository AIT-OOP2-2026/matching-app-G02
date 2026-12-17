from flask import Blueprint, render_template
from peewee import fn
from models import User, Profile, Lifestyle
from models.user import GENDERS
from models.profile import INCOME_RANGES

# Blueprintの作成
dashboard_bp = Blueprint('dashboard', __name__, url_prefix='/dashboard')

# 年齢層の区切り: (下限, 上限, 表示名)  ※登録できる年齢は18〜80歳
AGE_GROUPS = [
    (18, 19, '10代'),
    (20, 29, '20代'),
    (30, 39, '30代'),
    (40, 49, '40代'),
    (50, 59, '50代'),
    (60, 69, '60代'),
    (70, 80, '70代以上'),
]


def count_by(field):
    """指定した列の値ごとの人数を {値: 人数} の辞書で返す。"""
    query = (field.model
             .select(field, fn.COUNT(field.model.id).alias('n'))
             .group_by(field))
    return {getattr(row, field.name): row.n for row in query}


def gender_stats():
    """男女比: 性別ごとの人数。"""
    counts = (User
              .select(User.gender, fn.COUNT(User.user_id).alias('n'))
              .group_by(User.gender))
    counts = {row.gender: row.n for row in counts}
    return {'labels': GENDERS, 'values': [counts.get(g, 0) for g in GENDERS]}


def age_stats():
    """年齢層: 年代ごとの人数。"""
    counts = count_by(Profile.age)
    values = [sum(n for age, n in counts.items() if low <= age <= high)
              for low, high, _ in AGE_GROUPS]
    return {'labels': [label for _, _, label in AGE_GROUPS], 'values': values}


def income_stats():
    """年収: 年収の区分ごとの人数。"""
    counts = count_by(Profile.annual_income)
    return {'labels': [label for _, label in INCOME_RANGES],
            'values': [counts.get(lower, 0) for lower, _ in INCOME_RANGES]}


def yes_no_stats(field):
    """喫煙・飲酒: 「する」「しない」の人数。"""
    counts = count_by(field)
    return {'labels': ['する', 'しない'],
            'values': [counts.get(True, 0), counts.get(False, 0)]}


@dashboard_bp.route('/')
def index():
    stats = {
        'gender': gender_stats(),
        'age': age_stats(),
        'income': income_stats(),
        'smoking': yes_no_stats(Lifestyle.smoking),
        'drinking': yes_no_stats(Lifestyle.drinking),
    }
    return render_template('dashboard.html', title='データの集計', stats=stats,
                           user_count=User.select().count(),
                           profile_count=Profile.select().count(),
                           lifestyle_count=Lifestyle.select().count())
