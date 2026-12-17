from flask import Blueprint, render_template, request, redirect, url_for, abort
from models import db, User, Profile, Lifestyle
from models.profile import (AGE_OPTIONS, HEIGHT_OPTIONS, WEIGHT_OPTIONS,
                            DEVIATION_OPTIONS, INCOME_RANGES)

# Blueprintの作成
detail_bp = Blueprint('detail', __name__, url_prefix='/details')

# 年収の区分として選べる値(下限)の一覧
INCOME_VALUES = [lower for lower, label in INCOME_RANGES]


def read_form():
    """フォームの入力を型変換して返す。選択肢にない値や不正な入力は400エラーにする。"""
    try:
        profile = {
            'age': int(request.form['age']),
            'height': int(request.form['height']),
            'weight': int(request.form['weight']),
            'annual_income': int(request.form['annual_income']),
            'deviation_score': float(request.form['deviation_score']),
        }
        smoking = request.form['smoking']
        drinking = request.form['drinking']
    except (KeyError, ValueError):
        abort(400)

    # プルダウンに用意した選択肢の中にあるか確認
    if (profile['age'] not in AGE_OPTIONS
            or profile['height'] not in HEIGHT_OPTIONS
            or profile['weight'] not in WEIGHT_OPTIONS
            or profile['annual_income'] not in INCOME_VALUES
            or profile['deviation_score'] not in DEVIATION_OPTIONS):
        abort(400)

    # 喫煙・飲酒は '1'(する) か '0'(しない) のどちらか
    if smoking not in ('0', '1') or drinking not in ('0', '1'):
        abort(400)
    lifestyle = {'smoking': smoking == '1', 'drinking': drinking == '1'}
    return profile, lifestyle


@detail_bp.route('/<int:user_id>/edit', methods=['GET', 'POST'])
def edit(user_id):
    """プロフィールと生活習慣を、1つの画面でまとめて登録・編集する。"""
    user = User.get_or_none(User.user_id == user_id)
    if not user:
        return redirect(url_for('user.list'))

    profile = Profile.get_or_none(Profile.user == user_id)
    lifestyle = Lifestyle.get_or_none(Lifestyle.user == user_id)

    if request.method == 'POST':
        profile_data, lifestyle_data = read_form()

        # 2つのテーブルを更新するので、途中で失敗したら両方なかったことにする
        with db.atomic():
            if profile:
                for key, value in profile_data.items():
                    setattr(profile, key, value)
                profile.save()
            else:
                Profile.create(user=user, **profile_data)

            if lifestyle:
                for key, value in lifestyle_data.items():
                    setattr(lifestyle, key, value)
                lifestyle.save()
            else:
                Lifestyle.create(user=user, **lifestyle_data)

        return redirect(url_for('user.list'))

    return render_template('detail_edit.html', user=user,
                           profile=profile, lifestyle=lifestyle,
                           ages=AGE_OPTIONS, heights=HEIGHT_OPTIONS,
                           weights=WEIGHT_OPTIONS, deviations=DEVIATION_OPTIONS,
                           incomes=INCOME_RANGES)