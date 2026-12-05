# HotWire CNC

自作4軸電熱線CNCの機械・回路・ソフトウェア設計、開発管理、システム統合および配布を行う親リポジトリ。

**文書版:** 0.2.0-draft（2026-11-28）  
**状態:** 設計・開発計画。実装済み・加工可能・安全認証済みであることを示すものではない。

## 目指す完成形

Windows 11 / Ubuntu 24.04 LTS 上のローカルGUIから、翼型DATまたはCAD由来の左右輪郭を入力し、翼設計、SolidWorks用曲線の出力、材料配置、4軸加工プログラム生成、加工前検証、USB接続したESP32による実機加工、ログ・校正を行う。直線・斜め端面切断、複数枚の連続加工にも対応する。翼以外の線織面形状にも利用可能とする。

```mermaid
flowchart TD
  DAT[翼型DAT + 設計パラメータ] --> W[翼設計]
  CAD[CAD由来の輪郭CSV] --> G[共通輪郭データ]
  W --> G
  G --> O[CAD用曲線出力]
  G --> CAM[CAM・材料配置・加工前検証]
  CAM --> C[PC実機操作]
  C <-->|USB Serial| FW[ESP32-S3]
  FW --> M[XYUV・加熱回路]
  FW --> L[ログ・状態監視]
```

V1.0はブラウザGUIを標準とし、WindowsではEXE/ショートカット、Ubuntuではアプリケーションランチャーからクリック起動できることを目標とする。専用ウィンドウは将来の追加機能（pywebview候補）とし、初期開発に要求しない。開発者はWindows 11 x64とUbuntu 24.04 LTS x64のどちらでも、同じソースからネイティブに開発・テストできる構成とする。正式Windows版はWindows上でビルドし、開発ツールを導入していないWindows PCで動作を確認する。

## 文書の読み方

| 文書 | 内容 |
|---|---|
| [docs/SYSTEM_SPEC.md](docs/SYSTEM_SPEC.md) | 完成形・機能要求・暫定ハード仕様・責務・受入条件 |
| [docs/FIRST_STEPS.md](docs/FIRST_STEPS.md) | 初回の具体的な操作・Git設定・Codex開始手順 |
| [docs/GUI_ARCHITECTURE.md](docs/GUI_ARCHITECTURE.md) | ブラウザ/専用ウィンドウ分離、起動・配布・OS差の方針 |
| [ROADMAP.md](ROADMAP.md) | Phase 0–14の実装順序・完了条件と、任意のPhase 15 |
| [AGENTS.md](AGENTS.md) | Codexへの常時適用ルール |
| [DEVELOPMENT_STATUS.md](DEVELOPMENT_STATUS.md) | 現在地点、次のタスク、未確認事項 |
| [CHANGELOG.md](CHANGELOG.md) | 設計文書の改訂履歴 |
| [docs/DEVELOPMENT_GUIDE.md](docs/DEVELOPMENT_GUIDE.md) | Git・環境構築・試験・リリース手順 |
| [docs/INTERFACES.md](docs/INTERFACES.md) | 座標・データ形式・通信・工程の初期仕様案 |
| [docs/SAFETY.md](docs/SAFETY.md) | 安全要求・試験前チェック・異常時動作 |
| [docs/CODEX_WORKFLOW.md](docs/CODEX_WORKFLOW.md) | Codexへの依頼例・再開・終了手順 |
| [templates/TASK.md](templates/TASK.md) / [templates/EXPERIMENT.md](templates/EXPERIMENT.md) | タスク・試験記録のひな形 |
| `repositories.yaml` / `toolchain.yaml` | リポジトリ・ツールチェーンの管理用初期ファイル |

## リポジトリ構成

親は `hotwire-cnc`、子は `hotwire-cnc_〇〇` とする。外側の `HotWire_CNC_workspace/` 自体はGit管理しない。各子リポジトリを兄弟ディレクトリに配置し、必要なPhaseでのみ作成する。ソースの正本は各リポジトリに一つとし、配布専用ソースを二重管理しない。

## 開発開始

最初はPhase 0。`DEVELOPMENT_STATUS.md` と `ROADMAP.md` を確認し、GitHubの親リポジトリ、ライセンス、開発環境、既存設計・購入部品の棚卸しを行う。まず [docs/FIRST_STEPS.md](docs/FIRST_STEPS.md) を参照。詳細は [docs/DEVELOPMENT_GUIDE.md](docs/DEVELOPMENT_GUIDE.md)。

現時点でアプリ、ファームウェア、回路図、インストーラ、子リポジトリはこの文書一式に含まれていない。実機操作コマンドは実装と確認が完了したものだけを使用する。
