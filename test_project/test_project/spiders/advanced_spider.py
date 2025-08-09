import scrapy
from scrapy import Request
import json


class AdvancedSpider(scrapy.Spider):
    name = "advanced"
    
    custom_settings = {
        'USER_AGENT': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'DOWNLOAD_DELAY': 1,  # 1秒の遅延
        'CONCURRENT_REQUESTS': 2,  # 同時リクエスト数
    }
    
    def start_requests(self):
        # カスタムヘッダーを持つリクエスト
        headers = {
            'Accept': 'application/json',
            'Accept-Language': 'ja-JP,ja;q=0.9,en;q=0.8',
        }
        
        urls = [
            'https://httpbin.org/headers',
            'https://httpbin.org/user-agent',
            'https://httpbin.org/get',
        ]
        
        for url in urls:
            yield Request(
                url=url,
                headers=headers,
                callback=self.parse_json,
                meta={'dont_redirect': True}  # リダイレクトを無効化
            )
    
    def parse_json(self, response):
        # JSONレスポンスをパース
        try:
            data = json.loads(response.text)
            yield {
                'url': response.url,
                'status': response.status,
                'data': data,
                'request_headers': dict(response.request.headers),
            }
        except json.JSONDecodeError:
            self.logger.error(f'Failed to parse JSON from {response.url}')