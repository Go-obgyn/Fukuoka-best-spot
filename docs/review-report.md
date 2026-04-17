# レビュー報告

全体として、Flask app factory・Blueprint 分離・フォーム/サービス/ストレージの責務分割は素直で、MVP の骨格はかなり読みやすいです。一方で、`design.md` 準拠という観点では「写真主導の見せ方」と「管理フォームの完成度」に未達があり、DB/マイグレーション/seed も PostgreSQL 実機での再現確認がまだ残っています。

## pass

- アーキテクチャは beginner-friendly です。`app/__init__.py` を起点に `blueprints` / `forms` / `models` / `services` / `storage` が分かれており、`docs/architecture.md` に沿った読み方がしやすいです。
- 公開導線と管理導線の最小セットは揃っています。`spots` で一覧/詳細、`admin` で登録/編集、`auth` でログインを分けていて、責務の境界は明確です。
- `app/static/css/app.css` の色・角丸・カード表現は、`design.md` のコーラル基調、控えめな影、丸みのある UI という方向性に概ね合っています。
- 自動テストでは最低限の代表導線を押さえています。`pytest` は 6 件すべて成功し、一覧、詳細、未公開の非表示、管理画面の登録/編集、画像アップロードの happy path は確認できました。
- Docker/PostgreSQL 実機確認はできませんでしたが、代替として一時 SQLite DB で `flask --app app:create_app db upgrade`、`python scripts/seed_master.py`、`python scripts/seed_demo.py` を実行し、seed を再実行しても `areas:4 / categories:4 / users:1 / spots:3 / spot_images:3` で安定することは確認しました。

## needs follow-up

- `design.md` の「写真主導」にはまだ届いていません。`app/templates/main/index.html` のヒーローは実写やスポット画像ではなく、`app/static/css/app.css` のグラデーション前提になっており、`design.md` の「Large photo-driven or image-backed block」とずれています。
- 一覧ページは現時点でページネーションも future-ready な受け皿もありません。`app/templates/spots/index.html` はカードグリッドのみなので、件数が増えたときの見通しと拡張ポイントを先に置いたほうがよいです。
- 管理フォームのエラー表示が不均一です。`app/templates/admin/spot_form.html` では `title` 以外の項目にフィールド単位のエラーメッセージがほぼ出ておらず、`design.md` / `docs/ux-plan.md` の「エラー位置がすぐ分かる」に未達です。
- 画像管理は「複数枚アップロード」まではできていますが、運用に必要な細部が不足しています。新規アップロード時に alt text を個別入力できず、既存画像の削除・並び替えもなく、カバー画像選択も既存画像にしか効きません。`design.md` の media セクション要件と管理 UX を詰める余地があります。
- 地図編集は preview 止まりです。`app/static/js/maps.js` は緯度経度を手入力したあとに再センタリングするだけで、`docs/frontend-plan.md` にある「マーカー操作で緯度経度を hidden input に反映する」実装にはなっていません。
- `docs/data-model.md` と実装が少しずれています。たとえば `Spot` モデルは `access_info` / `price_note` / `reservation_url` を持たず、`website_url` ではなく `official_url` を使っています。初心者が docs を正本として読む前提なら、この差分は早めに揃えたほうが安全です。
- マイグレーションも docs で宣言した制約まで届いていません。`migrations/versions/67e9c0d8e71a_initial_schema.py` には `publication_status` 関連 index、`users.role` の check、`spot_images` の一意制約や primary image 制約が入っていないため、仕様書どおりの再現性はまだ弱いです。

## unresolved risk

- PostgreSQL と Docker Compose の本番想定フローは未検証です。`docker compose up -d db` は Docker daemon 未起動で失敗したため、`README.md` に書かれたセットアップ手順がそのまま通るか、Alembic が PostgreSQL 上で同じ挙動をするかは残課題です。
- `app/services/spots.py` の slug 生成は重複解決をしていません。同名スポットを新規登録した場合、DB 一意制約に当たって 500 になる可能性があり、create/edit フローの運用リスクです。
- `app/static/js/maps.js` は `title` と `address` をそのまま HTML として popup に差し込んでいます。管理画面入力がそのまま public detail に出る構造なので、保存型 XSS の入口になりえます。
- テストは happy path 中心です。フォーム入力エラー、権限エラー、slug 重複、画像削除、地図未設定時の編集更新などの失敗系が未カバーなので、今後の拡張時に regressions を見落としやすいです。
