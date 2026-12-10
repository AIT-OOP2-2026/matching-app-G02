"""一覧表示の確認用サンプルデータを投入するスクリプト。

使い方: python seed.py
（users テーブルが空のときだけ投入する）
"""
from models import initialize_database, db, User, Profile, Lifestyle

SAMPLES = [
    # name, gender, height, weight, age, annual_income, deviation_score, smoking, drinking
    ('山田 太郎', '男性', 172.5, 65.0, 25, 4500000, 55.0, False, True),
    ('佐藤 花子', '女性', 158.0, 50.2, 23, 3800000, 60.5, False, False),
    ('鈴木 一郎', '男性', 180.3, 78.4, 31, 6200000, 52.0, True, True),
    ('高橋 美咲', '女性', 162.4, 53.1, 28, 5100000, 63.0, False, True),
]


def main():
    initialize_database()
    with db:
        if User.select().exists():
            print('users にデータがあるため投入をスキップしました。')
            return
        for name, gender, h, w, age, income, dev, smoke, drink in SAMPLES:
            user = User.create(name=name, gender=gender)
            Profile.create(user=user, height=h, weight=w, age=age,
                           annual_income=income, deviation_score=dev)
            Lifestyle.create(user=user, smoking=smoke, drinking=drink)
        # プロフィール未登録時の表示確認用
        User.create(name='田中 未登録', gender='その他')
    print('サンプルデータを投入しました。')


if __name__ == '__main__':
    main()
