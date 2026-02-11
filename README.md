# Data Analysis AI Assistant (Multi-Agent System)

Streamlit と Azure OpenAI / OpenAI Function Calling を活用した、マルチエージェント構成のデータ分析 AI アシスタントです。
ユーザーの自然言語による質問に対して、複数の専門エージェントが連携してデータを特定・読み込み・分析・可視化し、回答を生成します。

## 主な機能

- **マルチエージェント・アーキテクチャ**:
    - **Manager Agent**: 全体の指揮・調整を行います。
    - **Data Selector Agent**: データカタログ (`data/catalog.yaml`) を基に、必要なファイルを特定します。
    - **Data Loader Agent**: ファイルの中身を読み込みます (CSV, PDF, TXT対応)。
    - **Analyst Agent**: データを分析し、回答を生成します。Pythonコード実行によるグラフ作成も可能です。
- **セマンティックレイヤーの外出し**: データ定義を `data/catalog.yaml` で管理し、プログラム修正なしでデータセットを追加・変更できます。
- **エージェントプロンプトの外出し**: 各エージェントの指示を `data/agent_prompts.yaml` で管理し、容易に調整可能です。
- **グラフ生成**: 分析結果を可視化する必要がある場合、`matplotlib/seaborn` を使用してグラフ画像を生成し、チャット画面に表示します。

## セットアップ

### 1. 前提条件
- Python 3.10 以上
- `uv` パッケージマネージャー (推奨)

### 2. インストール
リポジトリをクローンし、依存ライブラリをインストールします。

```bash
uv pip install -r requirements.txt
```

### 3. 環境変数の設定
`.env.example` を `.env` にコピーし、APIキー等を設定してください。

```bash
cp .env.example .env
```

`.env` の設定項目:
- `API_TYPE`: `azure` または `openai`
- `AZURE_OPENAI_ENDPOINT` / `OPENAI_API_KEY`: 各サービスの接続情報
- `AZURE_OPENAI_DEPLOYMENT_NAME` / `OPENAI_MODEL_NAME`: 使用するモデル名

## データの準備

### データセットの追加
1. 分析したいデータファイル (CSV, TXT, PDF等) を `data/` フォルダに配置します。
2. `data/catalog.yaml` にデータセットの定義 (タイトル、ファイル名、説明) を追記します。

### プロンプトの調整
エージェントの挙動を変更したい場合は、`data/agent_prompts.yaml` を編集してください。

## アプリケーションの起動

以下のコマンドで Streamlit アプリを起動します。

```bash
streamlit run app.py
```

ブラウザで `http://localhost:8501` にアクセスし、チャット欄に質問を入力してください。

例:
- 「利用可能なデータセットを教えて」
- 「2024年の売上傾向をグラフで表示して」
