# free-ai-dev-stack

<!-- SECTION:ORG_GOVERNANCE_START (共通ガバナンス領域：直接編集厳禁・ADM-PS-OrgManagement-strict同期対象) -->
<details>
<summary>📘 組織標準ガイドライン・正本ドキュメント（1.2系／クリックして展開）</summary>

本リポジトリは組織標準ガイドライン（1.2系・個人アカウント適応版）準拠の AI 協調型開発リポジトリです（利用AIは所有者が許可したものに限る。機密情報・認証情報を未許可の外部AIへ入力しない）。

- **正本ドキュメント:** [`AGENTS.md`](AGENTS.md)（開発フロー・合意ゲート・変更権限境界） / [`TECH_STACK.md`](TECH_STACK.md)（技術標準・命名規則） / [`SECURITY.md`](SECURITY.md)（脆弱性窓口・禁止事項） / [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md)（設計・復旧手順） / [`docs/adr/`](docs/adr/)（設計判断記録）
- **開発・PR基本ルール:** `main` 直接プッシュ禁止。作業ブランチから PR を起票し、単体テスト同時作成・CI合格・担当者による正確性保証のうえ Squash マージ（通常ルート＝所有者確認／厳格ルート＝所有者の明示承認必須）。
- **編集境界・初期設定:** 本セクション（`ORG_GOVERNANCE`）の直接編集は禁止。案件固有の記述は下段 `PROJECT_CUSTOM` のみ編集すること（`ADM-PS-OrgManagement-strict` からの新規立ち上げ時は初期セットアップPRで `.github/CODEOWNERS` の先頭 `*` 保護行を解除する）。

</details>
<!-- SECTION:ORG_GOVERNANCE_END -->

<!-- SECTION:PROJECT_CUSTOM_START (プロジェクト個別領域：案件ごとに自由に編集) -->
ローカルLLMエージェント開発環境を、可能な限り無料構成で再現するための実装リポジトリです。

## 目的

- Cline + LiteLLM Proxy のローカル実行環境を作る
- 無料APIのフォールバック構成でコーディング支援を回す
- Google Colab MCP をGPUオフロード先として接続できる状態にする

## クイックスタート（macOS）

前提: Python 3.10 以上（推奨 3.11）

```bash
# 1) 環境変数を準備
cp .env.example .env

# 2) 依存をセットアップ
bash scripts/setup_macos.sh

# 3) LiteLLMを起動
bash scripts/start_litellm.sh

# 4) ヘルスチェック
bash scripts/check_litellm_health.sh
```

## 主要ファイル

- `litellm_config.yaml`: モデル優先順とフォールバック定義
- `.env.example`: 必須環境変数テンプレート
- `.clinerules`: 実装時の運用ルール
- `config/cline_mcp_settings.sample.json`: Cline向けMCP設定テンプレート
- `scripts/transcribe_meeting.py`: Groq Whisperによる文字起こしCLI

## ドキュメント

- `docs/SETUP.md`: 初期構築手順
- `docs/WORKFLOW.md`: 音声 -> 仕様書ワークフロー
- `docs/COLAB_MCP.md`: Colab MCP接続手順
- `docs/TROUBLESHOOTING.md`: 代表的なエラー対処
- `docs/ACCEPTANCE.md`: 受け入れ判定チェックリスト

## 注意

- 無料枠・モデル名・料金は変更される可能性があります。
- 実運用時は各公式ドキュメントで最新情報を確認してください。
> 命名規則の例外: 既存リポジトリ名 `free-ai-dev-stack` は改名しない（デプロイ・リンク破壊回避）。公開範囲も所有者の決定を維持する。
<!-- SECTION:PROJECT_CUSTOM_END -->
