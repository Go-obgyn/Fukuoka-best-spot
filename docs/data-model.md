# データモデル定義

このドキュメントは、Flask-SQLAlchemy で実装する PostgreSQL スキーマの基準を定める。  
実装ではここに書いたエンティティ、制約、公開条件を優先し、DB ファイルや手作業の修正で代替しない。

## 共通ルール

- すべてのテーブルは主キー `id` を持つ
- 監査列は原則として `created_at` と `updated_at` を持つ
- 文字列は `snake_case` のカラム名を使う
- 公開用に使う値には一意制約またはチェック制約を付ける
- 削除はできるだけ論理削除か公開状態の変更で扱い、物理削除は限定する
- 画像本体は DB に保存しない。DB にはメタデータのみを保持する

## エンティティ一覧

### 1. areas

福岡市内や周辺エリアを表すマスタ。

| カラム | 型 | 制約 | 説明 |
| --- | --- | --- | --- |
| id | bigint | PK | 主キー |
| slug | varchar | UNIQUE, NOT NULL | URL 用の識別子 |
| name | varchar | NOT NULL | 表示名 |
| description | text | NULL | 補足説明 |
| sort_order | integer | NOT NULL, DEFAULT 0 | 一覧表示順 |
| is_active | boolean | NOT NULL, DEFAULT true | 利用可否 |
| created_at | timestamp | NOT NULL | 作成日時 |
| updated_at | timestamp | NOT NULL | 更新日時 |

制約とインデックス:
- `UNIQUE (slug)`
- `INDEX (is_active, sort_order)`

### 2. categories

スポットの種別を表すマスタ。例: カフェ、観光、グルメ、宿泊。

| カラム | 型 | 制約 | 説明 |
| --- | --- | --- | --- |
| id | bigint | PK | 主キー |
| slug | varchar | UNIQUE, NOT NULL | URL 用の識別子 |
| name | varchar | NOT NULL | 表示名 |
| description | text | NULL | 補足説明 |
| sort_order | integer | NOT NULL, DEFAULT 0 | 一覧表示順 |
| is_active | boolean | NOT NULL, DEFAULT true | 利用可否 |
| created_at | timestamp | NOT NULL | 作成日時 |
| updated_at | timestamp | NOT NULL | 更新日時 |

制約とインデックス:
- `UNIQUE (slug)`
- `INDEX (is_active, sort_order)`

### 3. users

管理画面や編集操作を行うユーザー。

| カラム | 型 | 制約 | 説明 |
| --- | --- | --- | --- |
| id | bigint | PK | 主キー |
| email | varchar | UNIQUE, NOT NULL | ログイン識別子 |
| password_hash | varchar | NOT NULL | パスワードハッシュ |
| display_name | varchar | NOT NULL | 表示名 |
| role | varchar | NOT NULL | `admin` / `editor` など |
| is_active | boolean | NOT NULL, DEFAULT true | 利用可否 |
| last_login_at | timestamp | NULL | 最終ログイン日時 |
| created_at | timestamp | NOT NULL | 作成日時 |
| updated_at | timestamp | NOT NULL | 更新日時 |

制約とインデックス:
- `UNIQUE (email)`
- `CHECK (role IN ('admin', 'editor'))` を基本とし、必要なら将来拡張する

### 4. spots

公開される施設・場所の本体データ。検索、詳細、地図、一覧の中心になる。

| カラム | 型 | 制約 | 説明 |
| --- | --- | --- | --- |
| id | bigint | PK | 主キー |
| area_id | bigint | FK, NOT NULL | 所属エリア |
| category_id | bigint | FK, NOT NULL | 所属カテゴリ |
| created_by_user_id | bigint | FK, NOT NULL | 作成者 |
| updated_by_user_id | bigint | FK, NULL | 最終更新者 |
| slug | varchar | UNIQUE, NOT NULL | URL 用の識別子 |
| title | varchar | NOT NULL | スポット名 |
| summary | varchar | NULL | 一覧用の短い説明 |
| description | text | NULL | 詳細説明 |
| address | varchar | NULL | 住所 |
| latitude | numeric | NULL | 緯度 |
| longitude | numeric | NULL | 経度 |
| access_info | text | NULL | アクセス情報 |
| opening_hours | text | NULL | 営業時間 |
| price_note | text | NULL | 料金の目安 |
| website_url | varchar | NULL | 公式サイト |
| reservation_url | varchar | NULL | 予約導線 |
| publication_status | varchar | NOT NULL, DEFAULT 'draft' | 公開状態 |
| published_at | timestamp | NULL | 公開日時 |
| featured_rank | integer | NULL | 注目枠の表示順 |
| is_featured | boolean | NOT NULL, DEFAULT false | 注目表示対象 |
| created_at | timestamp | NOT NULL | 作成日時 |
| updated_at | timestamp | NOT NULL | 更新日時 |

制約とインデックス:
- `UNIQUE (slug)`
- `INDEX (area_id, publication_status, featured_rank)`
- `INDEX (category_id, publication_status)`
- `INDEX (publication_status, published_at)`
- `INDEX (is_featured, featured_rank)`
- `INDEX (created_by_user_id)`
- `INDEX (updated_by_user_id)`

外部キー:
- `area_id -> areas.id`
- `category_id -> categories.id`
- `created_by_user_id -> users.id`
- `updated_by_user_id -> users.id`

削除方針:
- `areas` と `categories` は、参照中の `spots` がある限り物理削除しない
- `spots` は原則として `publication_status='archived'` で退避し、完全削除は限定する

### 5. spot_images

スポットに紐づく画像メタデータ。

| カラム | 型 | 制約 | 説明 |
| --- | --- | --- | --- |
| id | bigint | PK | 主キー |
| spot_id | bigint | FK, NOT NULL | 紐づくスポット |
| storage_key | varchar | NOT NULL | 保存先キーまたは相対パス |
| alt_text | varchar | NOT NULL | 代替テキスト |
| caption | varchar | NULL | キャプション |
| sort_order | integer | NOT NULL, DEFAULT 0 | 表示順 |
| is_primary | boolean | NOT NULL, DEFAULT false | 代表画像かどうか |
| width | integer | NULL | 画像幅 |
| height | integer | NULL | 画像高さ |
| mime_type | varchar | NULL | MIME 種別 |
| byte_size | bigint | NULL | ファイルサイズ |
| created_at | timestamp | NOT NULL | 作成日時 |
| updated_at | timestamp | NOT NULL | 更新日時 |

制約とインデックス:
- `INDEX (spot_id, sort_order)`
- `INDEX (spot_id, is_primary)`
- `UNIQUE (spot_id, sort_order)`
- 1 スポットにつき代表画像は 1 枚までにする。PostgreSQL では部分一意制約、またはアプリ側チェックで保証する

外部キー:
- `spot_id -> spots.id`

削除方針:
- `spots` を完全削除した場合は `spot_images` を連鎖削除する
- 画像ファイルの削除はアプリ側でメタデータ削除と同時に扱う

## 関係

- `areas 1 --- n spots`
- `categories 1 --- n spots`
- `users 1 --- n spots`
- `spots 1 --- n spot_images`

スポットは 1 つのエリアと 1 つのカテゴリに属する前提とする。  
将来、複数カテゴリを許可したくなった場合は中間テーブルを追加し、既存の `category_id` は互換維持のために残す。

## 公開モデル

公開状態は `spots.publication_status` で管理する。

- `draft`: 編集中。一般公開しない
- `published`: 公開中。検索結果、一覧、詳細に表示する
- `archived`: 非公開。過去データとして保持するが、一般公開しない

運用ルール:

- 公開一覧と検索は `publication_status='published'` のみ対象にする
- 公開時に `published_at` を設定する
- 下書き保存は公開状態を変えない
- 非公開化は `archived` に切り替える

将来の拡張候補:

- 予約公開が必要になったら `scheduled_at` を追加する
- 履歴管理が必要になったら `spot_versions` を別テーブルで持つ

## 画像モデル

画像はファイルシステムまたは将来のオブジェクトストレージに置き、DB には参照情報のみを保存する。

- `storage_key` は保存先を抽象化したキーにする
- ローカル開発では相対パス、ステージング以降ではストレージキーでもよい
- `alt_text` は公開画像では必須にする
- 一覧表示用に `sort_order` と `is_primary` を持つ
- 画像サイズが取得できる場合は `width` と `height` を保存する

画像取得 URL は直接 DB に固定せず、アプリ層で `storage_key` から生成する。  
これにより、ローカルファイル保存から S3 などのストレージへ移行しても、`spot_images` の構造を大きく変えずに済む。

## 将来対応の考え方

- エリア階層が必要になったら `areas.parent_id` を追加する
- タグやハッシュタグが必要になったら `spot_tags` の中間テーブルを追加する
- 多言語対応が必要になったら `spot_translations` と `category_translations` に分ける
- 監査や差分確認が必要になったら `audit_logs` を追加する
- 物理削除の要件が増えたら、まず `archived` 運用で足りるか確認してから削除フローを変える

