import datetime
from peewee import Model, ForeignKeyField, DateTimeField
from .db import db
from .user import User


# 「誰が(from_user)、誰に(to_user)」ライクしたかを記録するテーブル
class Like(Model):
    from_user = ForeignKeyField(User, column_name='from_user_id',
                                backref='likes_sent', on_delete='CASCADE')
    to_user = ForeignKeyField(User, column_name='to_user_id',
                              backref='likes_received', on_delete='CASCADE')
    created_at = DateTimeField(default=datetime.datetime.now)   # ライクした日時

    class Meta:
        database = db
        table_name = 'likes'
        # 同じ人が同じ相手に、2回ライクできないようにする
        indexes = (
            (('from_user', 'to_user'), True),
        )