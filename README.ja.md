# evidence-chain（日本語ガイド）

**一次情報検証・デフォルト懐疑（反証チェック）・失敗記憶（閉じた扉）を AI エージェントへ組み込む軽量オープンソーススキル。**

**Claude Code / Codex CLI / Antigravity** 共通の `SKILL.md` 形式＋外部ライブラリ不要の Python 3 検証スクリプトで構成されています。

## 解決する課題
- AI が二次まとめや古い噂をそのまま断定してしまう
- 1回の試算だけで「高確信」と決めつけ、反証条件を書かない
- 過去に失敗して却下した手法を別セッションで何度も繰り返す

## 3つの仕組み
1. **一次情報 `[FACT]` ゲート**: 日付（`YYYY-MM-DD`）と一次ソース（論文・公式仕様・実測コマンド等）がない断定をエラー検知。
2. **反証前提 `[HYPOTHESIS]` ゲート**: 確信度（`low/med/high`）・観測回数（`high` は3回以上必須）・反証条件（`falsify_by`）を強制。
3. **閉じた扉（`closed_doors.md`）**: 反証された仮説や効かなかった施策を日付・理由つきで記録し、再発を防止。

## クイックスタート
```bash
python3 scripts/verify_claims.py \
  --ledger templates/claim_ledger.md \
  --closed-doors templates/closed_doors.md

python3 tests/test_verify_claims.py
```

## ライセンス
MIT License — Copyright (c) 2026 LaplaceZETA
