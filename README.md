# アプリ名: あなたとマッチ

> アプリ名は、プロジェクトの顔でもあるので、適切な命名を行ってください。

---

概要:
> 概要には、このアプリで何ができるのかを簡潔に書きましょう。

講義内資料サンプルコード

ユーザー、製品、注文のデータ登録を行う簡易アプリケーション

データをデータベース(SQLite)に保管するためのサンプルコードを見せつつ外部ライブラリの使用方法について学ばせるためのサンプルです。
グループワークの際に、このリポジトリを各グループのOrganizationにてforkしてもらい、開発を進めます。

## アピールポイント

この部分に、発表に替わる内容を書きます。
アプリケーション動作のサンプル動画などを貼り付けられると良いです。
※動画の貼り付けは、GIFアニメーションなどでも可です。

## 動作条件: require

> 動作に必要な条件を書いてください。

```bash
python 3.14 or higher

# python lib
Flask==3.1.3
peewee==4.5.3
```

## 使い方: usage

> このリポジトリのアプリを動作させるために行う手順を詳細に書いてください。

```bash
$ python app.py
# Try accessing "http://localhost:8080" in your browser.
```


ファイル名

分類

データ項目

user.py

ユーザー基本情報

ID、名前、性別

profile.py

プロフィール情報

身長、体重、年齢、年収、偏差値

lifestyle.py

生活習慣情報

喫煙、飲酒

# データベース設計

## 1. 概要

SQLite3を用いてユーザー情報を管理する。
データを「ユーザー基本情報」「プロフィール情報」「生活習慣情報」の3種類に分け、共通のユーザーIDによって関連付ける。

## 2. ファイル構成

```text
models/
├── user.py
├── profile.py
└── lifestyle.py
```

## 3. ユーザー基本情報（user.py）

### 3-1. 変数名

| 項目 | 変数名 | データ型 |
|---|---|---|
| ユーザーID | `user_id` | int |
| 名前 | `name` | str |
| 性別 | `gender` | str |

### 3-2. 関数名

| 関数名 | 処理内容 |
|---|---|
| `create_user(user_id, name, gender)` | ユーザーの登録 |
| `get_user(user_id)` | ユーザー情報の取得 |
| `get_all_users()` | 全ユーザー情報の取得 |
| `update_user(user_id, name, gender)` | ユーザー情報の更新 |
| `delete_user(user_id)` | ユーザーの削除 |

## 4. プロフィール情報（profile.py）

### 4-1. 変数名

| 項目 | 変数名 | データ型 | 単位 |
|---|---|---|---|
| ユーザーID | `user_id` | int | なし |
| 身長 | `height` | float | cm |
| 体重 | `weight` | float | kg |
| 年齢 | `age` | int | 歳 |
| 年収 | `annual_income` | int | 円 |
| 偏差値 | `deviation_score` | float | なし |

### 4-2. 関数名

| 関数名 | 処理内容 |
|---|---|
| `create_profile(user_id, height, weight, age, annual_income, deviation_score)` | プロフィールの登録 |
| `get_profile(user_id)` | プロフィールの取得 |
| `get_all_profiles()` | 全プロフィールの取得 |
| `update_profile(user_id, height, weight, age, annual_income, deviation_score)` | プロフィールの更新 |
| `delete_profile(user_id)` | プロフィールの削除 |

## 5. 生活習慣情報（lifestyle.py）

### 5-1. 変数名

| 項目 | 変数名 | データ型 |
|---|---|---|
| ユーザーID | `user_id` | int |
| 喫煙 | `smoking` | bool |
| 飲酒 | `drinking` | bool |

### 5-2. 関数名

| 関数名 | 処理内容 |
|---|---|
| `create_lifestyle(user_id, smoking, drinking)` | 生活習慣情報の登録 |
| `get_lifestyle(user_id)` | 生活習慣情報の取得 |
| `get_all_lifestyles()` | 全生活習慣情報の取得 |
| `update_lifestyle(user_id, smoking, drinking)` | 生活習慣情報の更新 |
| `delete_lifestyle(user_id)` | 生活習慣情報の削除 |

## 6. SQLite3のテーブル構成

| テーブル名 | 管理する情報 | 対応ファイル |
|---|---|---|
| `users` | ユーザー基本情報 | `user.py` |
| `profiles` | プロフィール情報 | `profile.py` |
| `lifestyles` | 生活習慣情報 | `lifestyle.py` |

データベースファイル名は `users.db` とする。

## 7. 関数の共通命名ルール

| 接頭辞 | 処理内容 | SQL文 |
|---|---|---|
| `create_` | データの登録 | INSERT |
| `get_` | データの取得 | SELECT |
| `get_all_` | 全データの取得 | SELECT |
| `update_` | データの更新 | UPDATE |
| `delete_` | データの削除 | DELETE |

## 8. 共通データのルール

- すべてのテーブルで `user_id` を共通の識別番号とする。
- 変数名と関数名はスネークケース（snake_case）で統一する。
- 身長はcm、体重はkg、年収は円で管理する。
- 喫煙・飲酒はTrue（する）、False（しない）で管理する。
- SQLite3ではTrueを1、Falseを0として保存する。
- 1人のユーザーに対して、プロフィール情報と生活習慣情報をそれぞれ1件登録する。
- `users` の `user_id` を主キーとする。
- `profiles` と `lifestyles` の `user_id` を主キーおよび外部キーとする。
- ユーザーを削除する場合は、関連するプロフィール情報と生活習慣情報も削除する。

##　9.  グラフの作成
- 男女比の円グラフ
- 喫煙状況の円グラフ 
　 飲酒状況の円グラフ 
- 年齢分布の棒グラフ