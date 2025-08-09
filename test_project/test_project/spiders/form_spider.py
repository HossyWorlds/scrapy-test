import scrapy
from scrapy import FormRequest


class FormSpider(scrapy.Spider):
    name = "form"
    allowed_domains = ["httpbin.org"]
    start_urls = ["https://httpbin.org/forms/post"]
    
    def parse(self, response):
        # フォームの送信例
        return FormRequest.from_response(
            response,
            formdata={
                'custname': 'Test User',
                'custtel': '123-456-7890',
                'custemail': 'test@example.com',
                'size': 'large',
                'topping': ['bacon', 'cheese'],
                'delivery': '13:00',
                'comments': 'This is a test order'
            },
            callback=self.after_post
        )
    
    def after_post(self, response):
        # POSTレスポンスを処理
        self.logger.info(f'Response status: {response.status}')
        yield {
            'url': response.url,
            'status': response.status,
            'body': response.text[:500],  # 最初の500文字のみ
        }