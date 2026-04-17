# Fukuoka Best Spot

福岡市を中心とした観光名所を、写真と要点で探せる Flask 製の Web サイトです。  
公開向けの一覧・詳細ページと、初心者でも扱いやすい登録 / 編集の管理画面を同じリポジトリで運用します。

## 1. 前提

- Python 3.10+
- Docker Desktop
- PostgreSQL は `docker compose` で起動
- `docker compose up -d db` の前に Docker Desktop を起動しておく

## 2. 初回セットアップ

1. 依存関係をインストールします。

   ```bash
   pip install -r requirements.txt
   ```

2. 環境変数ファイルを作成します。

   ```bash
   copy .env.example .env
   ```

3. DB を起動します。

   ```bash
   docker compose up -d db
   ```

## 3. DB 起動

```bash
docker compose up -d db
```

停止:

```bash
docker compose down
```

## 4. migration 実行

初回:

```bash
flask --app app:create_app db upgrade
```

モデル変更後に migration を作る場合:

```bash
flask --app app:create_app db migrate -m "describe change"
flask --app app:create_app db upgrade
```

## 5. seed 実行

基礎データ:

```bash
python scripts/seed_master.py
```

デモデータとローカル画像:

```bash
python scripts/seed_demo.py
```

`seed_demo.py` は Wikimedia Commons の写真を取得し、`app/uploads/seed/` に保存します。出典とライセンスのリンクは一覧・詳細・ヒーローに表示し、ネットワーク取得に失敗した場合は SVG プレースホルダーにフォールバックします。

## 6. 開発サーバ起動

```bash
flask --app app:create_app --debug run
```

## 7. テスト実行

```bash
pytest
```

## 8. 共同開発時のルール

- `main` へ直接 push しない
- feature branch を使う
- PR は小さく保つ
- schema 変更時は migration を同じ PR に含める
- docs / seed / workflow が変わる場合は関連文書も同じ PR で更新する
- DB 本体や `.env`、runtime upload は Git に含めない

## 9. モデル変更時の注意

- モデル変更時は migration を同じ PR に必ず含める
- migration 作成後に `flask --app app:create_app db upgrade` で適用確認する
- seed への影響がある場合は `scripts/seed_master.py` / `scripts/seed_demo.py` も更新する

## 10. ディレクトリ概要

```text
app/
  blueprints/
  forms/
  models/
  services/
  storage/
  static/
  templates/
  uploads/
docs/
migrations/
scripts/
tests/
```

## 11. UI と設計の正本

- UI の判断は `design.md` を最優先にします
- 構成は `docs/architecture.md`、`docs/data-model.md`、`docs/development-workflow.md` を参照してください
