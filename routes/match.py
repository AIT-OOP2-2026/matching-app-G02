from flask import Blueprint, render_template, request, redirect, url_for, abort
from peewee import JOIN
from models import User, Profile, Lifestyle, Like

# Blueprintの作成
match_bp = Blueprint('match', __name__, url_prefix='/match')


@match_bp.route('/')
def index():
    """Match画面。「自分」を選ぶと、ライクのボタンと、ライクされた人が表示される。"""
    users = User.select().order_by(User.user_id)

    # ?me=ユーザーID で「自分」を指定する。存在しないIDなら未選択にする
    me_id = request.args.get('me', type=int)
    me = User.get_or_none(User.user_id == me_id) if me_id else None

    context = dict(users=users, me=me, others=[], sent_ids=set(),
                   received=[], matches=[])

    if me:
        # 自分以外のユーザーを、プロフィール・生活習慣つきで取得する
        others = list(User
                      .select(User, Profile, Lifestyle)
                      .join(Profile, JOIN.LEFT_OUTER, attr='profile')
                      .switch(User)
                      .join(Lifestyle, JOIN.LEFT_OUTER, attr='lifestyle')
                      .where(User.user_id != me.user_id)
                      .order_by(User.user_id))

        # 自分がライクした相手のID
        sent_ids = {like.to_user_id
                    for like in Like.select().where(Like.from_user == me.user_id)}

        # 自分にライクしてくれた人(新しい順)
        received = list(Like
                        .select(Like, User)
                        .join(User, on=Like.from_user)
                        .where(Like.to_user == me.user_id)
                        .order_by(Like.created_at.desc()))
        received_ids = {like.from_user_id for like in received}

        # お互いにライクした人(マッチ成立)
        matches = [u for u in others
                   if u.user_id in sent_ids and u.user_id in received_ids]

        context.update(others=others, sent_ids=sent_ids,
                       received=received, matches=matches)

    return render_template('match.html', **context)


def read_pair():
    """フォームから「自分」と「相手」を取り出して、ユーザーとして返す。"""
    try:
        me_id = int(request.form['me'])
        to_id = int(request.form['to'])
    except (KeyError, ValueError):
        abort(400)

    me = User.get_or_none(User.user_id == me_id)
    to = User.get_or_none(User.user_id == to_id)
    # 存在しないユーザー、または自分自身へのライクは受け付けない
    if not me or not to or me.user_id == to.user_id:
        abort(400)
    return me, to


@match_bp.route('/like', methods=['POST'])
def like():
    me, to = read_pair()
    # すでにライク済みなら、何もしない(二重登録を防ぐ)
    if not Like.get_or_none((Like.from_user == me.user_id) & (Like.to_user == to.user_id)):
        Like.create(from_user=me, to_user=to)
    return redirect(url_for('match.index', me=me.user_id))


@match_bp.route('/unlike', methods=['POST'])
def unlike():
    me, to = read_pair()
    Like.delete().where((Like.from_user == me.user_id) & (Like.to_user == to.user_id)).execute()
    return redirect(url_for('match.index', me=me.user_id))