# 開発ワークフロー

このドキュメントは、GitHub で共同開発する前提の作業ルールを定める。  
DB は PostgreSQL、ORM は Flask-SQLAlchemy、マイグレーションは Flask-Migrate を使う。  
DB ファイルや生成物はリポジトリに含めない。

## 基本方針

- 変更は 1 つの目的ごとに小さく分ける
- スキーマ変更は必ず migration とセットで行う
- seed は再実行可能で、環境を同じ状態に戻せることを重視する
- ローカル DB と共有環境の DB を混同しない
- 共同編集では、同じ migration ファイルを複数人が同時に触らない

## ブランチ運用

1. 作業開始前に最新の `main` を取り込む
2. ブランチは `codex/<ticket-or-date>-<topic>` の形式にする
3. 1 ブランチ 1 目的を守る
4. 実装、migration、seed、関連ドキュメントは同じブランチで揃える
5. PR を出す前に最新 `main` を取り込み、migration の head を確認する
6. 競合が残る状態ではマージしない

ブランチ名の例:

- `codex/0421-add-spot-images`
- `codex/fix-seed-idempotency`

## migration の扱い

### 作成ルール

- モデルを変えたら、同じ PR で migration を追加する
- 既に適用された migration を後から書き換えない
- `flask --app app:create_app db upgrade` が空 DB から通ることを確認する
- 既存データを壊す変更は、先に backfill migration を入れる

### 競合が起きたとき

複数ブランチが同時に migration を追加すると、head が分岐することがある。

対応方針:

- まず各 migration の目的を確認する
- 片方を消して統合するのではなく、原則として両方を残す
- 必要なら merge migration を追加して head を 1 本に戻す
- 同じカラムや同じ制約を触っている場合は、後続 migration で整合させる
- 競合解消後は、空 DB への `upgrade` を再確認する

### スキーマ変更の順序

1. モデル変更
2. migration 追加
3. 必要なら seed 更新
4. 関連テスト更新
5. ドキュメント更新

## seed の責任

`scripts/seed_master.py` は、再現可能な環境を作るための正本にする。

### seed が担当するもの

- `areas`
- `categories`
- 最低限の `users`
- ローカル確認に十分な `spots`
- `spot_images` のメタデータ

### seed のルール

- 何度実行しても壊れないことを優先する
- 既存レコードは slug や email などの安定キーで upsert する
- 乱数や実行日時に依存しない
- migration 後に実行する
- 開発者が手で入れた DB 状態を正規データとして扱わない

### seed の責務分離

- master seed: 共有したい基準データ
- sample seed: ローカルでの動作確認用データ

マスター系データは `areas` と `categories` のような基礎情報を担当し、サンプル系データは一覧、検索、詳細、編集の動作確認に必要な量を担当する。

## ローカル DB と共有ステージング DB の役割

### ローカル DB

- 目的: 実装、デバッグ、migration 検証
- 破棄して作り直せることを前提にする
- migration と seed を適用して再構築する
- 他人の作業に影響しない

### 共有ステージング DB

- 目的: PR の手動確認、統合確認、再現確認
- ローカル専用の検証データを入れない
- 変更は migration と seed から反映する
- 手作業での直接更新はしない
- スキーマ差分の確認対象は常に main 系列と一致させる

### 分離ルール

- ローカル用の DB URL と共有環境用の DB URL を必ず分ける
- ローカルのファイル DB を共有しない
- ステージングでデータを壊す可能性がある操作は、事前に migration と seed の内容を確認する

## スキーマ変更ルール

- 物理削除より、まず互換性を保つ変更を優先する
- `NOT NULL` 追加は、先に default か backfill を入れる
- カラム名変更は、即時 rename より add-copy-switch-drop の順を基本にする
- 制約追加は、既存データに当たらないことを確認してから行う
- インデックスは必要性を明記して追加する
- 外部キーの `ON DELETE` 方針を曖昧にしない
- 生 SQL は PostgreSQL 機能が必要な場合に限定する

推奨パターン:

- 追加は互換的に行う
- 使用箇所を切り替える
- 古い列や古い経路を消すのは後続 PR に分ける

## 共同作業ルール

- schema を触る PR では、変更対象の model と migration を明記する
- seed を変えた場合は、何を再現対象にしたかを PR に書く
- 他人の migration ファイルを勝手に上書きしない
- 競合が出たら、先に状況を共有してから merge migration を作る
- DB ファイル、ダンプ、生成済みデータはコミットしない
- API や UI が DB 変更に依存する場合は、同じ PR で影響範囲を揃える

## 最低限の確認順

1. migration を適用できること
2. seed を再実行できること
3. 必要なテストが通ること
4. 共有環境に影響が出ないこと
5. PR に差分概要と残リスクを書くこと

