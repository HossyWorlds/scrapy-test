# Scrapy テストプロジェクト

このプロジェクトはScrapyの様々な機能を試すための実験環境です。

## セットアップ

```bash
# Scrapyのインストール（済み）
pip3 install scrapy

# プロジェクトディレクトリに移動
cd test_project
```

## 作成したスパイダー

### 1. example_spider - 基本的なスクレイピング
引用サイトから名言を収集します。

```bash
scrapy crawl example_spider
```

### 2. books_spider - 詳細ページへの遷移
本の一覧から詳細ページに遷移して情報を収集します。

```bash
scrapy crawl books
```

### 3. advanced_spider - カスタムヘッダーとJSON処理
カスタムヘッダーを使用してJSONレスポンスを処理します。

```bash
scrapy crawl advanced
```

### 4. form_spider - フォーム送信
フォームデータをPOSTで送信します。

```bash
scrapy crawl form
```

## 主な機能

### Items（アイテム）
`items.py`に定義：
- `BookItem` - 本の情報を構造化
- `QuoteItem` - 引用の情報を構造化

### Pipelines（パイプライン）
`pipelines.py`に実装：
- `JsonWriterPipeline` - データをJSON形式で保存
- `PriceValidationPipeline` - 価格データの検証と変換
- `DuplicatesPipeline` - 重複データの除去
- `SqlitePipeline` - SQLiteデータベースへの保存（設定でコメントアウト中）

### Middlewares（ミドルウェア）
`middlewares.py`に実装：
- `RandomUserAgentMiddleware` - ランダムなUser-Agentを設定
- `ProxyMiddleware` - プロキシの設定（実装例）
- `CustomRetryMiddleware` - カスタムリトライ処理

### Settings（設定）
`settings.py`の主な設定：
- `DOWNLOAD_DELAY = 1` - リクエスト間の遅延（1秒）
- `CONCURRENT_REQUESTS_PER_DOMAIN = 1` - ドメインごとの同時リクエスト数
- `LOG_LEVEL = 'INFO'` - ログレベル
- `RETRY_TIMES = 3` - リトライ回数

## データ出力

### JSONファイルへの出力
```bash
scrapy crawl example_spider -o quotes.json
```

### CSVファイルへの出力
```bash
scrapy crawl books -o books.csv
```

### カスタム出力（JsonWriterPipeline使用時）
自動的に`{spider_name}_items.json`という名前で保存されます。

## 開発時のコマンド

### 新しいスパイダーの作成
```bash
scrapy genspider new_spider example.com
```

### Scrapyシェルでのテスト
```bash
scrapy shell "https://example.com"
```

シェル内で使えるコマンド：
```python
response.css('title::text').get()
response.xpath('//title/text()').get()
response.css('a::attr(href)').getall()
```

### 設定の確認
```bash
scrapy settings --get BOT_NAME
```

## 注意事項

- `robots.txt`を尊重する設定になっています（`ROBOTSTXT_OBEY = True`）
- リクエスト間隔を設定して、サーバーに負荷をかけないようにしています
- 実際のWebサイトをスクレイピングする際は、利用規約を確認してください