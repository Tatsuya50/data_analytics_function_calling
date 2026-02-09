# Data Analysis AI Assistant

Azure OpenAI と Function Calling を使用して、フォルダ内のデータを分析・回答する Streamlit アプリケーションです。

## セットアップ

1. **前提条件**:
    - Python 3.10 以上 (推奨)
    - `uv` がインストールされていること

2. **仮想環境の作成と依存ライブラリのインストール**:
    ```bash
    uv pip install -r requirements.txt
    ```

3. **環境変数の設定**:
    `.env.example` ファイルをコピーして `.env` にリネームし、Azure OpenAI の情報を入力してください。
    ```bash
    cp .env.example .env
    ```
    - `AZURE_OPENAI_ENDPOINT`: Azure OpenAI のエンドポイント (例: `https://resource-name.openai.azure.com/`)
    - `AZURE_OPENAI_API_KEY`: API キー
    - `AZURE_OPENAI_DEPLOYMENT_NAME`: デプロイメント名 (モデル名)

## データの配置

`data` フォルダに分析したいファイルを配置してください。
- 対応フォーマット: `.txt`, `.csv`, `.json`, `.md`, `.pdf`

## アプリケーションの起動

以下のコマンドでアプリを起動します。
```bash
streamlit run app.py
```

## 機能

- **ファイル一覧**: `data` フォルダ内のファイルを認識します。
- **ファイル読み込み**: 必要に応じてファイルの中身を読み込み、質問に回答します。
- **PDF対応**: PDFファイルの内容もテキストとして読み込み可能です。
