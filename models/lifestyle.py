from peewee import Model, ForeignKeyField, BooleanField
from .db import db
from .user import User


# ユーザーの生活習慣(1ユーザーにつき1件)
class Lifestyle(Model):
    user = ForeignKeyField(User, column_name='user_id', unique=True,
                           backref='lifestyles', on_delete='CASCADE')
    smoking = BooleanField()    # 喫煙する=True
    drinking = BooleanField()   # 飲酒する=True

    class Meta:
        database = db
        table_name = 'lifestyles'