# GUI・起動方式・配布設計

文書版: 0.2.0-draft。実装前の方針。専用ウィンドウ化はV1.0の必須要件ではない。

## 1. 共通構成

```mermaid
flowchart TD
  B[通常ブラウザ: V1.0] --> A[共通React/Three.js GUI]
  D[専用WebView: 将来] -.-> A
  A <-->|HTTP / WebSocket| S[FastAPIバックエンド]
  S --> G[翼設計 / CAM / client]
  G <-->|USB Serial| F[ESP32]
```

両OSで同じGUI、API、幾何演算を利用する。OS固有処理を必要箇所に限定する。USBのポート名・権限、ユーザーデータ保存先、Web描画エンジン、実行ファイル/インストーラは差が残る。

## 2. studioの構造候補（Phase 13）

```text
hotwire-cnc_studio/
├── frontend/               # React / TypeScript / Three.js
├── src/hotwire_cnc_studio/
│   ├── backend/            # HTTP / WebSocket API
│   ├── services/           # 下位パッケージを統合
│   └── launcher/
│       ├── server.py        # 起動、準備完了、終了
│       ├── browser.py       # 標準ブラウザ表示
│       └── desktop.py       # 将来追加、初期には作らない
├── packaging/
│   ├── windows/
│   └── ubuntu/
├── tests/
├── pyproject.toml
└── uv.lock
```

CLI候補: `uv run hotwire --browser`（標準）、`--headless`（開発用、必要に応じて）、`--desktop`（将来採用時）。未実装。機械制御や計算をランチャー内に置かない。下位ライブラリはGUIなしでも利用できる。

## 3. 起動と終了

起動時は127.0.0.1のみにbindし、利用可能ポートを確保してサーバーの準備完了を確認してからブラウザを開く。既存インスタンスを識別し、多重起動で同じUSB機器を奪い合わない。起動失敗時は原因とログ保存先を表示する。初期状態は加熱OFF・自動運転禁止。

通常ブラウザのタブ閉鎖はプロセス終了と同義ではない。明示的なアプリ終了操作を用意し、運転中は加熱OFF・安全停止を要求し、状態確認後にシリアルやサーバーを終了する。操作セッションの喪失はハートビート等で検出し、加工中は安全停止へ移行する。バックエンドのクラッシュや通信断はFWが監視して加熱OFF・安全停止する。停止不能・位置不確実時には物理遮断や再原点復帰が必要。物理非常停止が独立して機能することを前提とする。

ローカルサーバーも外部Webページから攻撃され得る。Host/Origin検証、認証されたセッション、CSRF対策、操作権限と排他、WebSocket認証を設計。外部リンクや任意HTMLを制御用WebViewで開かない。GUIアセットは同梱し、CDNやインターネット依存を避ける。

## 4. 開発と配布

| 対象 | Windows 11 x64 | Ubuntu 24.04 x64 |
|---|---|---|
| 開発 | uv/Python、Node.js/npm、ESP-IDF | 同左 |
| ビルド | Windows CI / PyInstaller onedir | Ubuntu 24.04 CI / PyInstaller onedir |
| 初期配布 | ZIP、EXEをダブルクリック | tar.gz、ユーザー用ランチャー登録 |
| 正式配布 | インストーラとショートカット | .desktop登録/削除手段 |
| 起動先 | 既定ブラウザ | 既定ブラウザ |
| 将来候補 | pywebview + WebView2等 | pywebview + GTK/Qt等 |

Python、uv、Node.js、Git、ESP-IDFを一般利用者に要求しないことが目標。ただしブラウザ、USBドライバ/権限、OSランタイム等の前提は明記。Ubuntuの全バージョンを保証しない。設定とログはplatformdirs等によるユーザー領域、配布アセットは読み取り専用でも動作させる。ユーザーの設定をアップデートで無断上書きしない。

## 5. 専用ウィンドウ化の判断（Phase 15）

第一候補はpywebview。WindowsはWebView2等、UbuntuはGTK/WebKitGTKまたはQt/QtWebEngine等の候補を検証する。uvの管理PythonとOSのGUIバインディングの組み合わせ、WebViewランタイム、WebGL、GPU、ファイルダイアログ、描画性能、PyInstallerとの互換性、配布サイズを確認する。Electron等は代替候補。採用前に依存を追加せず、ブラウザモードを残す。

## 6. 合格条件

両OSのクリーン環境で、クリック起動、オフライン、模擬機、3D描画、ファイル入出力（日本語・空白パス）、ポート競合、二重起動、異常起動、明示終了、GUI/サーバー異常、USB切断を試験する。安全関連は模擬機・非加熱から開始。OS別・方式別の結果を記録する。実機未試験は未確認とする。

## 参考資料

- PyInstaller: https://pyinstaller.org/en/stable/
- pywebview: https://pywebview.flowrl.com/guide/installation
- 描画エンジン: https://pywebview.flowrl.com/guide/web_engine
