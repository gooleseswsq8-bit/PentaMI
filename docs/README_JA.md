# PentaMI - プロフェッショナルデスクトップアプリケーション 🚀

**日本語版** | [English](./README_EN.md) | [Tiếng Việt](./README_VI.md)

---

## 📋 概要

PentaMIはPythonで開発されたプロフェッショナルなデスクトップアプリケーションで、モダンなPygame GUIと高性能なFastAPI バックエンドサービスを組み合わせています。

### ✨ 主な機能

- 🎮 **モダンPygame GUI** - ユーザーフレンドリーなグラフィカルインターフェース
- 🚀 **高性能API** - 非同期対応のFastAPIバックエンド
- ⌨️ **カスタムホットキー対応** - カスタマイズ可能なキーボードショートカット
- 🔄 **状態管理** - 堅牢なアプリケーション状態処理
- 📦 **柔軟な設定管理** - 簡単な構成管理
- 🌐 **WebSocket対応** - リアルタイム通信
- 🪟 **Windows スタートアップ統合** - 自動起動機能
- 📦 **プロフェッショナルなパッケージング** - 単一.exe配布

---

## 🛠️ システム要件

- **OS**: Windows 10 以降
- **RAM**: 最小 2GB
- **ストレージ**: 空き容量 500MB
- **Python**: 3.11+ (自動インストール)

---

## 📥 インストール

### ステップ1: セットアップを実行
```bash
setup.bat
```

このスクリプトは自動的に以下を実行します：
- ✓ Python 3.11をチェック・インストール（必要な場合）
- ✓ 仮想環境を作成
- ✓ すべての依存パッケージをインストール

### ステップ2: アプリケーションを実行
```bash
run.bat
```

アプリケーションはWindowsの起動時に自動起動するかどうかを尋ねます。

---

## 🚀 クイックスタート

### オプション1: メインメニューを使用（推奨）
```bash
START_HERE.bat
```

メニューオプション：
- `[1]` インストール + 実行（最速）
- `[2]` インストールのみ
- `[3]` 実行のみ
- `[4]` .exeにパッケージ化
- `[5]` 配布パッケージを作成
- `[6]` クリーンアップ
- `[7]` ドキュメントを表示

### オプション2: 直接コマンド実行
```bash
# 初回
setup.bat

# 実行したい場合は常に
run.bat

# 実行ファイルを作成
package.bat
```

### オプション3: クイックセットアップ（全て同時）
```bash
install-all.bat
```

---

## 💻 使い方

### アプリケーションの実行
1. `run.bat` を実行
2. Windowsスタートアップ自動起動について尋ねられます
   - `[1]` を選択してWindows起動時に自動実行
   - `[2]` を選択して今回だけ実行

### 設定
`config/` フォルダ内のファイルを編集してください：
- `constants.py` - アプリケーション定数
- `settings.py` - アプリケーション設定

### 環境変数
- `PENTAMI_BASE_DIR` - アプリケーションの基本ディレクトリ
- `PENTAMI_ENV` - 実行モード（development/production）

---

## 📁 プロジェクト構成

```
PentaMI/
├── docs/
│   ├── README_EN.md        # 英語ドキュメント
│   ├── README_JA.md        # このファイル
│   ├── README_VI.md        # ベトナム語ドキュメント
│   └── DEPLOYMENT_GUIDE.md # デプロイメントガイド
├── config/
│   ├── constants.py        # 定数
│   ├── settings.py         # 設定
│   └── _init_.py
├── core/
│   ├── hotkey.py           # ホットキー管理
│   ├── state.py            # 状態管理
│   ├── window.py           # ウィンドウ管理
│   └── _init_.py
├── handlers/
│   ├── app_handler.py      # アプリケーションハンドラ
│   ├── event_handler.py    # イベントハンドラ
│   ├── hotkey_handler.py   # ホットキーハンドラ
│   └── _init_.py
├── ui/
│   ├── components.py       # UIコンポーネント
│   ├── renderer.py         # レンダリングエンジン
│   ├── themes.py           # テーマ
│   └── _init_.py
├── memory/
│   ├── exe.json            # 実行ファイルリスト
│   ├── hotkey.json         # ホットキーマッピング
│   ├── URL.json            # URL
│   └── _init_.py
├── main.py                 # メインエントリーポイント
├── server.py               # FastAPI サーバー
├── requirements.txt        # Python依存関係
└── [バッチスクリプト]
    ├── START_HERE.bat
    ├── setup.bat
    ├── run.bat
    ├── package.bat
    ├── install-all.bat
    ├── create-distribution.bat
    └── uninstall.bat
```

---

## 🔧 開発

### 依存パッケージの追加
```bash
# 仮想環境をアクティブ化
call venv\Scripts\activate.bat

# パッケージをインストール
pip install package_name

# requirements.txtを更新
pip freeze > requirements.txt
```

### 実行ファイルの作成
```bash
package.bat
```

結果: `dist/PentaMI.exe` または `dist/PentaMI/`

### 配布パッケージの作成
```bash
create-distribution.bat
```

結果: `distributions/PentaMI_v1.0.0_[timestamp]/`

---

## 🐛 トラブルシューティング

### 「Pythonが見つかりません」
- `setup.bat` を実行してPython 3.11をインストール
- Pythonが PATH に追加されていることを確認

### 「モジュールが見つかりません」
```bash
uninstall.bat  # クリーンアップ
setup.bat      # 再インストール
```

### アプリケーションが遅く実行される
- 不要なアプリケーションを閉じる
- システムリソースを確認
- アプリケーションを再起動

### ポート8000が既に使用中
- ポート8000を使用している他のアプリケーションを閉じる
- または `server.py` のポートを変更

---

## 📦 Python依存パッケージ

| パッケージ | バージョン | 目的 |
|-----------|-----------|------|
| pygame | 2.5.3 | GUI & グラフィックス |
| fastapi | 0.109.0 | Webフレームワーク |
| uvicorn | 0.27.0 | ASGI サーバー |
| pydantic | 2.5.3 | データ検証 |
| requests | 2.31.0 | HTTP クライアント |
| pyinstaller | 6.1.0 | 実行ファイルパッケージング |

---

## 🔄 バッチスクリプトリファレンス

| スクリプト | 目的 | 使用方法 |
|----------|------|--------|
| START_HERE.bat | メインメニュー | `START_HERE.bat` |
| setup.bat | 依存関係をインストール | `setup.bat` |
| run.bat | アプリケーションを実行 | `run.bat` |
| package.bat | .exeを作成 | `package.bat` |
| install-all.bat | セットアップ + パッケージング | `install-all.bat` |
| create-distribution.bat | 配布パッケージを作成 | `create-distribution.bat` |
| uninstall.bat | クリーンアップ | `uninstall.bat` |

---

## 📊 ワークフロー

### 初回（開発者）
```
1. START_HERE.bat → [1] インストール + 実行
2. コードを開発...
3. START_HERE.bat → [4] パッケージング
4. START_HERE.bat → [5] 配布パッケージを作成
5. distributions/PentaMI_v1.0.0_xxx/ フォルダを共有
```

### 定期的な更新
```
1. コードを変更
2. START_HERE.bat → [4] パッケージング
3. START_HERE.bat → [5] 配布パッケージを作成
4. 新しいフォルダを共有
```

### エンドユーザー向け
```
1. distributions/PentaMI_v1.0.0_xxx/ フォルダを受け取る
2. start.bat または PentaMI.exe を実行
3. ✓ アプリケーションが実行される（Pythonは不要）
```

---

## 🤝 貢献

貢献を歓迎します！以下をお願いします：

1. リポジトリをフォーク
2. フィーチャーブランチを作成
3. 変更を加える
4. プルリクエストを送信

大きな変更の場合は、まずissueを開いて相談してください。

---

## 📝 ライセンス

このプロジェクトはMITライセンスの下でライセンスされています。詳細は [LICENSE.txt](../LICENSE.txt) を参照してください。

---

## 📞 サポート

- 📧 メール: [support email]
- 🐛 Issues: [GitHub Issues](../../issues)
- 💬 Discussions: [GitHub Discussions](../../discussions)

---

## 👥 著者

**開発チーム**
- リードデベロッパー: [名前]
- 貢献者: [名前]

---

## 🎯 ロードマップ

- [ ] v1.1 - パフォーマンス最適化
- [ ] v1.2 - 追加テーマ
- [ ] v2.0 - Webインターフェース
- [ ] v2.1 - モバイルコンパニオンアプリ

---

## 📚 その他のリソース

- [デプロイメントガイド](./DEPLOYMENT_GUIDE.md) - 詳細なデプロイ手順
- [クイックスタートガイド](./QUICKSTART.md) - クイックリファレンス
- [プロジェクト情報](./INFO.md) - プロジェクト情報
- [貢献ガイド](../CONTRIBUTING.md) - 貢献方法

---

**バージョン**: 1.0.0  
**更新日**: 2025-12-30  
**ステータス**: ✅ 本番環境対応

---

**⭐ このプロジェクトが役に立つと思ったら、スターをお願いします！**
