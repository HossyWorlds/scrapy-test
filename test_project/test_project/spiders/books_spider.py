import scrapy


class BooksSpider(scrapy.Spider):
    name = "books"
    allowed_domains = ["books.toscrape.com"]
    start_urls = ["https://books.toscrape.com/"]
    
    def parse(self, response):
        # 各本の情報を取得
        for book in response.css('article.product_pod'):
            # 詳細ページへのリンクを取得
            detail_url = book.css('h3 a::attr(href)').get()
            
            if detail_url:
                # 詳細ページへリクエストを送信
                yield response.follow(detail_url, self.parse_book_detail)
        
        # 次のページへ
        next_page = response.css('li.next a::attr(href)').get()
        if next_page:
            yield response.follow(next_page, self.parse)
    
    def parse_book_detail(self, response):
        # 本の詳細情報を取得
        yield {
            'title': response.css('h1::text').get(),
            'price': response.css('p.price_color::text').get(),
            'availability': response.css('p.availability::text').re_first(r'(\d+) available'),
            'rating': response.css('p.star-rating::attr(class)').re_first(r'star-rating (\w+)'),
            'description': response.css('article.product_page > p::text').get(),
            'url': response.url,
        }