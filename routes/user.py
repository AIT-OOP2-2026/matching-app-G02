from flask import Blueprint, render_template, request, redirect, url_for, abort
from peewee import JOIN
from models import User, Profile, Lifestyle
from models.user import GENDERS

# Blueprintの作成
user_bp = Blueprint('user', __name__, url_prefix='/users')


@user_bp.route('/')
def list():

    # ユーザー・プロフィール・生活習慣を user_id で結合して1回で取得する
    # （プロフィール等が未登録のユーザーも表示できるよう LEFT OUTER JOIN）
    users = (User
             .select(User, Profile, Lifestyle)
             .join(Profile, JOIN.LEFT_OUTER, attr='profile')
             .switch(User)
             .join(Lifestyle, JOIN.LEFT_OUTER, attr='lifestyle')
             .order_by(User.user_id))

    return render_template('user_list.html', title='ユーザー一覧', items=users)


@user_bp.route('/add', methods=['GET', 'POST'])
def add():

    if request.method == 'POST':
        name = request.form['name'].strip()
        gender = request.form['gender']
        # 名前が空、または選択肢にない性別は受け付けない
        if not name or gender not in GENDERS:
            abort(400)
        user = User.create(name=name, gender=gender)
        # 登録できたら、そのまま年齢・身長などの入力画面へ移動する
        return redirect(url_for('detail.edit', user_id=user.user_id))

    return render_template('user_add.html', genders=GENDERS)


@user_bp.route('/edit/<int:user_id>', methods=['GET', 'POST'])
def edit(user_id):
    user = User.get_or_none(User.user_id == user_id)
    if not user:
        return redirect(url_for('user.list'))

    if request.method == 'POST':
        name = request.form['name'].strip()
        gender = request.form['gender']
        if not name or gender not in GENDERS:
            abort(400)
        user.name = name
        user.gender = gender
        user.save()
        return redirect(url_for('user.list'))

    return render_template('user_edit.html', user=user, genders=GENDERS)