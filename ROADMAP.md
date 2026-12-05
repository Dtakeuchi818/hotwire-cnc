# HotWire CNC 開発ロードマップ

文書版: 0.2.0-draft  
状態: 設計案（実装・実機評価未実施）  
対象: Windows 11 x64 / Ubuntu 24.04 LTS x64、ESP32-S3、4軸電熱線CNC

## 1. 目的と基本方針

翼型DAT（Airfoil Tools等）またはCAD由来の順序付き左右輪郭XYZ座標を入力し、翼設計、SolidWorks用曲線出力、材料配置、加工プログラム生成、実機制御、加工精度評価を行う。上反角用の斜め端面切断と複数枚連続加工に対応する。

- 下位機能を一つずつ実装し、単体試験・計測・記録を完了してから次へ進む。
- 原則1パッケージ1リポジトリ。必要になった時点で追加し、共通化は具体的な用途が生じてから行う。
- PCソフトはPython 3.12、uv、pytest。GUIはFastAPI、React、TypeScript、Vite、Three.js。組み込みはESP-IDF/C++。CADはSolidWorks VBA（任意、Windows専用）、回路はKiCad。
- 開発用と配布用のソースを二重管理しない。Gitタグと固定した依存関係から成果物を生成する。
- WindowsとUbuntuのどちらもネイティブ開発環境にできる。主開発OSを固定しない。
- WindowsとUbuntuで早期からテストする。実機なしでも設計、CAM、模擬通信を利用できるようにする。
- 実機の安全性はGUIやPCに依存させない。安全機能は各試験前に導入し、最後に統合評価する。

## 2. リポジトリと責務

| リポジトリ | 責務 | 作成Phase |
|---|---|---|
| hotwire-cnc | 全体仕様、機械、回路、統合試験、リリース | 0 |
| hotwire-cnc_firmware | ESP32、STEP/DIR、原点、補間、加熱、安全 | 1 |
| hotwire-cnc_client | PC通信、操作API、CLI、ログ、模擬通信 | 3 |
| hotwire-cnc_wing-designer | DAT、翼設計、対応点、中間断面、CAD出力 | 7 |
| hotwire-cnc_core | 共通データ型、検証、ファイル入出力 | 8 |
| hotwire-cnc_cam | 座標変換、加工軌道、材料、複数枚、検証 | 8 |
| hotwire-cnc_solidworks | CAD輪郭CSV出力VBAマクロ | 9 |
| hotwire-cnc_studio | 統合Web GUI、バックエンド、起動処理 | 13 |
| hotwire-cnc_distribution | 必要な場合のみ公開ページ、Releases | 任意 |

外側の `HotWire_CNC_workspace/` はGit管理せず、各Gitリポジトリを兄弟ディレクトリとして配置する。親リポジトリに各URL・コミットSHAを記録する。依存方向は studio → wing / cam / client、wing / cam → core（clientは必要な場合のみcoreへ依存）。wingとcamは直接依存させない。通信仕様とファイル仕様の正本は親リポジトリで管理し、実装と仕様の対応バージョンを記録する。

```text
HotWire_CNC_workspace/
├── hotwire-cnc/
│   ├── README.md
│   ├── AGENTS.md
│   ├── ROADMAP.md
│   ├── DEVELOPMENT_STATUS.md
│   ├── CHANGELOG.md
│   ├── LICENSE
│   ├── repositories.yaml
│   ├── toolchain.yaml
│   ├── config/
│   ├── mechanical/
│   ├── electronics/
│   ├── docs/
│   ├── scripts/
│   ├── experiments/
│   ├── integration_tests/
│   └── .github/workflows/
├── hotwire-cnc_firmware/
├── hotwire-cnc_client/
├── hotwire-cnc_wing-designer/
├── hotwire-cnc_core/
├── hotwire-cnc_cam/
├── hotwire-cnc_solidworks/
└── hotwire-cnc_studio/
```

各Pythonリポジトリは pyproject.toml、uv.lock、.python-version、src/、tests/、examples/、README.md、AGENTS.md、LICENSE、CIを持つ。ESP-IDF用環境とPC用uv環境は分離。Pythonパッケージは標準の依存メタデータを用い、ローカル開発時の兄弟ディレクトリへの参照は開発・統合用プロジェクトの設定で管理する。個別リポジトリの独立セットアップでは公開済みwheel等、またはコミット固定のGitソースを利用する。正式配布時は依存wheelの入手・解決も確認する。

## 3. Phase別ロードマップ

チェック済みのタスクは個別の完了条件を満たしたもの。確認結果は [DEVELOPMENT_STATUS.md](DEVELOPMENT_STATUS.md) に記録する。Phase 7–9は機械開発と並行可能。Phase 9のCAD入力はDAT由来の初回加工の必須条件ではない。

詳細仕様は [docs/SYSTEM_SPEC.md](docs/SYSTEM_SPEC.md)、開発手順は [docs/DEVELOPMENT_GUIDE.md](docs/DEVELOPMENT_GUIDE.md)、安全の前提は [docs/SAFETY.md](docs/SAFETY.md) を参照。Phaseの番号は管理用であり、物理的な依存関係を優先する。電熱線を取り付ける前に4軸の相対位置制限を確認する。

### Phase 0 — プロジェクト・Git管理環境
対象: hotwire-cnc

- [ ] 0.1 GitHubリポジトリ作成、ライセンス選定、初回コミット
- [x] 0.2 README、AGENTS、ROADMAP、DEVELOPMENT_STATUS、CHANGELOGの作成・レビュー
- [x] 0.3 全体仕様、座標系、通信、データ形式、安全、開発・配布方針の文書化（未確定はTBD）
- [ ] 0.4 Windows/UbuntuでGit、エディタ（VS Code等）、uv、Python 3.12の導入確認。まず手元のOSで開始し、他方の確認は別記録。
- [x] 0.5 repositories.yaml、toolchain.yaml作成。リポジトリ取得・状態確認スクリプトを整備（未コミット変更を上書きしない）
- [x] 0.6 Gitのmain/feature/fix運用、CIの基本、実験ログ様式を定義
- [x] 0.7 購入部品と実機製作状況の初回棚卸し。機械仕様と電源の詳細は必要になる段階で確認する。

完了条件: 両OSで開発開始手順を再現でき、次のタスクと未解決事項が明記されている。

### Phase 1 — ESP32開発環境・基本回路
対象: hotwire-cnc_firmware、hotwire-cnc/electronics

- [ ] 1.1 FWリポジトリ作成、ESP-IDF版固定、CMake・sdkconfig.defaults・board設定
- [ ] 1.2 両OSでhello_worldをビルド・書き込み・シリアル出力
- [ ] 1.3 GPIO出力、GPIO入力、タイマ周期信号、PWMの個別サンプル
- [ ] 1.4 低電圧電源、ヒューズ、遮断、GND、USB逆流防止、電源立上がり確認
- [ ] 1.5 KiCadで回路ブロック図・試験用回路図作成

完了条件: GPIO、タイマ、PWMを計測確認。リセット時の出力が安全側。両OSでビルド可能。

### Phase 2 — モータ単体制御
対象: hotwire-cnc_firmware

- [ ] 2.1 TMC2209のモジュール仕様・モータ定格確認、電源保護と電流設定
- [ ] 2.2 STEP/DIR/EN信号、固定周波数回転、正逆転
- [ ] 2.3 指定パルス数・周波数による移動、停止、加減速
- [ ] 2.4 UART設定・状態取得（使用モジュールに合わせる）
- [ ] 2.5 stepper_driver、step_generatorコンポーネント化、回帰試験

完了条件: パルス数・周波数・方向を計測し、回転量、発熱、停止を確認。無負荷だけでなく適切な負荷条件も後続で評価。

### Phase 3 — PC通信ライブラリ
対象: hotwire-cnc_client、hotwire-cnc_firmware

- [ ] 3.1 Pythonパッケージひな形、uv.lock、pytest、Windows/Ubuntu CI
- [ ] 3.2 pyserialによるポート列挙・装置ID確認・双方向通信
- [ ] 3.3 PING・GET_STATE・軸操作コマンド、ACKと完了の区別、エラー応答
- [ ] 3.4 軸操作API・CLI、タイムアウト・切断時の安全停止、ログ
- [ ] 3.5 模擬通信・異常応答テスト、両OSの実機接続確認

完了条件: CLIからモータ操作でき、接続失敗・通信途絶・不正コマンドを安全に処理する。

### Phase 4 — 1軸直動制御
対象: hotwire-cnc_firmware、hotwire-cnc_client

- [ ] 4.1 前後軸と上下軸をそれぞれ組み立て、steps/mm・方向設定
- [ ] 4.2 絶対・相対位置、速度、加速度、位置推定
- [ ] 4.3 NCスイッチ入力回路、開放（端到達・断線）検出、チャタリング対策、ハード/ソフトリミット
- [ ] 4.4 原点探索、バックオフ、低速再探索、停止後の再原点復帰方針
- [ ] 4.5 移動誤差、バックラッシ、原点再現性、脱調限界を外部計測
- [ ] 4.6 垂直軸の非通電時落下防止を確認

完了条件: 各軸の安全なmm単位移動と原点復帰が再現可能。実測から速度・加速度上限を設定。

### Phase 5 — 2軸・4軸同期制御
対象: hotwire-cnc_firmware、hotwire-cnc_client

- [ ] 5.1 2軸独立移動と直線補間（DDA）
- [ ] 5.2 4軸共通進捗、パルス同期、各軸速度制限
- [ ] 5.3 原点復帰順序、位置差・張力制限、機械座標管理。電熱線を張る前に、移動経路全体の最大線長・ばね余裕と安全なホーム方法を検証
- [ ] 5.4 台形加減速、連続区間の先読み、キュー・フロー制御
- [ ] 5.5 G-codeの限定仕様（XYUV、F、加熱・待機）と受理・完了通知
- [ ] 5.6 4軸同時パルス計測、非加熱ドライラン、バッファ枯渇・通信断試験

完了条件: 4軸が異なる移動量でも同時に目標到達し、連続軌道で不要な停止がない。指令送り速度の意味と安全制約をPC/FWで一致させる。

### Phase 6 — 加熱・電力計測・安全制御
対象: hotwire-cnc_firmware、hotwire-cnc_client、hotwire-cnc/electronics

- [ ] 6.1 独立加熱電源、MOSFET、ゲート駆動、プルダウン、ヒューズ、独立遮断回路
- [ ] 6.2 定格に余裕のある模擬抵抗負荷でPWM・電流・発熱・リセット時OFF試験
- [ ] 6.3 電圧・電流・平均電力計測（PWM時のサンプリングを検証）
- [ ] 6.4 換気・耐熱・短絡・張力対策の下で電熱線単体試験
- [ ] 6.5 PC操作、予熱・加熱停止、停止/非常停止/通信断/リセットでの安全動作
- [ ] 6.6 直線切断、速度・電力・溶融幅の実験、材料プロファイル作成
- [ ] 6.7 小さな矩形・円の等断面切断で曲線加工、速度変化の影響を評価（簡単な既知軌道を使用）

完了条件: 安全に加熱・遮断可能。直線切断の加工条件を測定し、異常後に自動再始動しない。非常停止はMCUに依存しない。垂直軸落下を防止する。

### Phase 7 — 翼設計ツール
対象: hotwire-cnc_wing-designer

- [ ] 7.1 パッケージ・CLI・両OS CI
- [ ] 7.2 DAT読み込み（Selig/Lednicer）、上下面分離、重複点処理、入力検証
- [ ] 7.3 無次元座標の補間・コサイン分割・共通x/c対応点
- [ ] 7.4 翼根/翼端翼型、翼弦、翼幅、テーパー、前後/上下オフセット、取り付け角・ねじり下げ
- [ ] 7.5 XYZ輪郭ペア、線織面、中間断面、翼面積等の計算・可視化
- [ ] 7.6 SLDCRV、CSV、ガイド曲線出力、SolidWorksでの読み込み・寸法比較

完了条件: 実機やSolidWorksがなくても設計・出力でき、Windows上のSolidWorksで曲線と寸法を確認できる。CAD曲線には溶融幅補正を含めない。

### Phase 8 — 基本CAMと共通データ構造
対象: hotwire-cnc_core、hotwire-cnc_cam、hotwire-cnc_wing-designer

- [ ] 8.1 既存実装から共通型・スキーマ・検証を抽出し、依存関係を整理
- [ ] 8.2 対応済み輪郭CSV入力、順序・単位・閉曲線・対応点の検証
- [ ] 8.3 CAD/部品/材料/機械座標の変換、XYUV支持点交点計算
- [ ] 8.4 溶融幅補正（まず2D近似、誤差を評価）、再サンプリング
- [ ] 8.5 加工軌道・掃引面の可視化、逆算による輪郭通過確認
- [ ] 8.6 ストローク・速度・線長/ばね伸び・干渉の基本検証、CSV/G-code出力
- [ ] 8.7 wing/cam→coreの配布用依存解決、クリーン環境でwheel導入試験
- [ ] 8.8 矩形・円・任意輪郭の基本加工データ生成、入力異常・加工不能形状の拒否

完了条件: 実機なしで入力輪郭から検証済みのXYUV軌道を生成できる。未検証プログラムは加工許可しない。

### Phase 9 — SolidWorks入力連携
対象: hotwire-cnc_solidworks、hotwire-cnc_cam

- [ ] 9.1 VBAマクロ：左右スケッチ選択、曲線評価、順序付け
- [ ] 9.2 最大点間距離・弦誤差、共通モデル座標、mm単位、特徴点出力
- [ ] 9.3 CAD由来の不等点数輪郭の同期（対応点優先、なければ特徴点間弧長等）
- [ ] 9.4 DAT由来とCAD由来を共通CAM入力へ統合、SolidWorks往復試験

完了条件: CAD入力からCAM軌道生成可能。任意のロフトが線織面と一致するとは限らないことを記録し、形状差を確認する。

### Phase 10 — 1枚の翼の自動加工
対象: hotwire-cnc_cam、hotwire-cnc_client、hotwire-cnc_firmware

- [ ] 10.1 材料の寸法・配置、進入/離脱、予熱、冷却、退避
- [ ] 10.2 プログラム送信、キュー、進捗、実行中異常・中止処理
- [ ] 10.3 模擬CNCと非加熱ドライラン、線全体と材料・治具の干渉確認
- [ ] 10.4 矩形翼、テーパー翼、ねじり下げ翼を段階的に実加工
- [ ] 10.5 加工面誤差、電熱線たわみ、再現性、材料条件評価

完了条件: 一枚の翼の設計から加工終了までCLIで実施できる。材料内部での不要な停止がない。異常時は加熱停止、再開は状態確認後のみ。

### Phase 11 — 上反角・材料端面加工
対象: hotwire-cnc_wing-designer、hotwire-cnc_cam

- [ ] 11.1 水平な製作形状と完成組立姿勢を分離（剛体変換）
- [ ] 11.2 直線・任意角度平面切断軌道、切断位置と角度の設定
- [ ] 11.3 斜め端面の材料モデル、仮想平行断面、加工余裕の管理
- [ ] 11.4 材料の端面先行切断、90°置き直し、治具・原点確認、翼型加工
- [ ] 11.5 接合面・翼幅・接合後上反角の実測、左右翼の照合

完了条件: 指定角の接合面を持つ翼を製作できる。材料の再配置はユーザー確認後に加工を再開する。

### Phase 12 — 複数枚の連続加工
対象: hotwire-cnc_cam、hotwire-cnc_client

- [ ] 12.1 GeometryとPartInstanceを分離、複製・移動・回転・ミラー
- [ ] 12.2 手動配置、異種翼の混在、同じ材料からの複数枚加工
- [ ] 12.3 加工順序、材料外側の部品間移動、部品ごとの加熱・再予熱
- [ ] 12.4 3D掃引面・他部品との干渉、材料支持、斜め端面での部品長さの差を検証
- [ ] 12.5 進捗・完了部品記録、材料交換時の確認、有人連続加工試験

完了条件: 複数枚を他部品を損傷せず順次加工できる。異常停止後の自動再開は禁止し、原点・材料状態を再確認する。

### Phase 13 — 統合GUI
対象: hotwire-cnc_studio

- [ ] 13.1 FastAPI/React/Vite/Three.js、Node.js版とnpm lock固定、両OS CI
- [ ] 13.2 Wing Design/CAD Import、3D翼プレビュー・CAD出力
- [ ] 13.3 Stock/Layout、Toolpath/Simulation、Angle Cut画面
- [ ] 13.4 Machine Control、Machining、Calibration/Logs画面
- [ ] 13.5 模擬CNCと実機の切替、WebSocket状態更新、操作競合防止
- [ ] 13.6 localhost限定、オフラインGUI静的ファイル同梱、共通サーバーとブラウザ起動ランチャーの分離、準備完了・多重起動・終了・異常時安全確認
- [ ] 13.7 PyInstallerの早期試験ビルド（Windows/Ubuntu別）、クリーン環境でクリック起動・エラー表示・ログ確認

完了条件: GUIから設計・検証・操作・加工できる。GUI終了や通信断でも安全が保たれる。Python/Node.js未導入の対象OSで試作配布物が起動する。

### Phase 14 — 回路統合・配布・総合評価
対象: hotwire-cncおよび全リポジトリ

- [ ] 14.1 単体試験済み回路のKiCad統合、ERC/DRC、熱・ノイズ・電源・保護の評価
- [ ] 14.2 専用基板製作と回帰試験（電源、軸、加熱、安全を下位から再確認）
- [ ] 14.3 GitHub Actionsで両OSのテスト・ビルド・リリース、ESP-IDFビルド
- [ ] 14.4 wheel/アプリ/FWバイナリ・書き込みマニフェスト・設定・マニュアル・ライセンス同梱
- [ ] 14.5 ソフト、FW、プロトコル、基板、スキーマ、SHA、依存関係、成果物ハッシュの記録
- [ ] 14.6 Windows/UbuntuのクリーンPCでオフライン動作、USB接続、加工、異常停止試験。開発ツール未導入のWindows 11 x64でインストーラによる導入・ショートカット起動・アンインストールを確認。Ubuntuの .desktop ランチャー登録・削除と、両OSのユーザーデータ保持を確認
- [ ] 14.7 精度・再現性・連続加工の最終評価、V1.0タグ・Releases公開

完了条件: 開発環境なしで対象OSに導入可能。実機の安全・精度・互換性を確認済みの構成として配布する。SolidWorksは任意のWindows専用ツール。Ubuntuは対象版に限定し、全Linux互換を保証しない。

### Phase 15 — 将来拡張（任意、V1.0の対象外）
対象: hotwire-cnc_studio。下位パッケージとブラウザモードは維持する。

- [ ] 15.1 pywebviewの最小検証: Windows WebView2、Ubuntu GTK/Qt候補、uv管理Python・PyInstallerとの相性、WebGL/Three.js描画、ファイル入出力。
- [ ] 15.2 採用可否の判断。必要ならElectron等を比較。採用時のみ専用ウィンドウランチャー追加、共通APIを利用しGUIを再実装しない。
- [ ] 15.3 両OSで配布・起動/終了・異常停止・ブラウザフォールバックを回帰試験。

完了条件: 採用した表示方式で同じ機能が利用でき、OS依存と追加ランタイムが明記される。採用見送りでもV1.0の合格を妨げない。

## 4. 共通の開発・試験手順

1. ROADMAPの次のタスクを選択。GitHub Issueに目的・対象リポジトリ・依存タスク・完了条件を記載。
2. feature/またはfix/ブランチで一機能のみ実装。既存の公共APIを不用意に変更しない。
3. 単体テスト、模擬通信、必要な実機試験。試験条件と閾値を試験前に決める。
4. README/examples/docsと回路図、ログ、計測結果を更新。未解決事項を記録。
5. 回帰テスト後mainへマージ。必要に応じて個別タグを付け、親リポジトリの固定SHAを更新。
6. DEVELOPMENT_STATUSを更新して終了。次回はそこから再開。

各タスクの記録には [templates/TASK.md](templates/TASK.md)、実験には [templates/EXPERIMENT.md](templates/EXPERIMENT.md) を利用する。

実機の合格基準値は未確定。安全上の上限は部品データシート・実測・設計検証で定める。オープンループのステップ数から得る位置は推定値で、脱調や実位置誤差は外部測定が必要。

## 5. 開発環境・パッケージ・配布

- 共通: Git、uv、Python 3.12。例: `uv python install 3.12`、各リポジトリで `uv sync --locked`、`uv run pytest`、`uv build`（実装・ロック作成後）。
- ESP-IDF: 公式手順で同じ検証済み版を導入し、環境を有効化。`idf.py set-target esp32s3`、`idf.py build`、`idf.py -p <PORT> flash monitor`。書込み時は駆動・加熱電源を遮断。
- GUI: 表示環境と機能本体を分離し、ブラウザモードをV1.0の標準とする。専用ウィンドウは将来拡張。詳細は [docs/GUI_ARCHITECTURE.md](docs/GUI_ARCHITECTURE.md)。Node.js版を固定し、フロントエンドで `npm ci`、`npm run build`。ビルド済みGUIをPythonアプリへ同梱。
- Pythonライブラリの通常依存はpyproject.tomlで記述。開発時のeditableソース参照は親の統合用設定に分離。個別CIではコミット固定Gitソースまたは公開済みwheelを利用。正式wheelはクリーン環境で解決試験。
- Windows/Ubuntuは別々に実行ファイルをビルド。PyInstallerはまずonedir。Ubuntu側はglibc等のOS依存が残る。一般利用者にはGit、Python、Node.js、ESP-IDFを要求しないが、対応ブラウザ・USBドライバ/権限は必要に応じて設定する。
- ソース、設定、テスト、ロック、CAD/KiCad設計データをGitで管理。ビルド生成物・仮想環境・node_modules・認証情報はコミットしない。大容量CADや実験データはGit LFS/外部保存を検討。
- 配布は親リポジトリのGitHub Releasesを第一候補とする。必要時のみ配布専用リポジトリを追加する。

参考公式資料:
- uv: https://docs.astral.sh/uv/concepts/projects/dependencies/
- uv: https://docs.astral.sh/uv/guides/projects/
- ESP-IDF: https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/get-started/start-project.html
- PyInstaller: https://pyinstaller.org/en/stable/usage.html

## 6. 初期の仮仕様・保留事項

機械幅800mm、前後軸有効400mm、上下軸有効150mm、NEMA17/TMC2209、NiCr80 φ0.3〜0.4mm、モータ/加熱用24V電源各5A候補。これらは確定・検証済み値ではない。ESP-IDFはv6.1.1を採用（導入・ビルド確認はPhase 1）。Node.jsの正確な版、モータ定格、ドライバ電圧余裕、電源容量、電熱線張力、加工速度・精度閾値、ライセンスは試験・検討で確定する。

V1.0では手動ネスティング・PWM加熱・限定G-codeを採用。自動ネスティング、温度/電力の閉ループ制御、張力計測、たわみ補償、Wi-Fi、STEP曲面出力は発展項目。
