# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter
import json
import sqlite3
from scrapy.exceptions import DropItem


class TestProjectPipeline:
    def process_item(self, item, spider):
        return item


class JsonWriterPipeline:
    def open_spider(self, spider):
        self.file = open(f'{spider.name}_items.json', 'w', encoding='utf-8')
        self.file.write('[')
        self.first_item = True
    
    def close_spider(self, spider):
        self.file.write('\n]')
        self.file.close()
    
    def process_item(self, item, spider):
        if not self.first_item:
            self.file.write(',')
        self.first_item = False
        
        line = json.dumps(dict(item), ensure_ascii=False, indent=2)
        self.file.write('\n' + line)
        return item


class PriceValidationPipeline:
    def process_item(self, item, spider):
        adapter = ItemAdapter(item)
        
        if adapter.get('price'):
            # 価格から通貨記号を削除して浮動小数点に変換
            price = adapter['price']
            price = price.replace('£', '').replace('$', '').strip()
            try:
                adapter['price'] = float(price)
            except ValueError:
                adapter['price'] = 0.0
                spider.logger.warning(f"Invalid price format: {price}")
        
        return item


class DuplicatesPipeline:
    def __init__(self):
        self.ids_seen = set()
    
    def process_item(self, item, spider):
        adapter = ItemAdapter(item)
        
        # タイトルをIDとして使用
        if adapter.get('title'):
            if adapter['title'] in self.ids_seen:
                spider.logger.info(f"Duplicate item found: {adapter['title']}")
                raise DropItem(f"Duplicate item: {adapter['title']}")
            else:
                self.ids_seen.add(adapter['title'])
        
        return item


class SqlitePipeline:
    def __init__(self):
        self.connection = None
        self.cursor = None
    
    def open_spider(self, spider):
        self.connection = sqlite3.connect('scraped_data.db')
        self.cursor = self.connection.cursor()
        
        # テーブル作成
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                spider_name TEXT,
                title TEXT,
                author TEXT,
                price REAL,
                data TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        self.connection.commit()
    
    def close_spider(self, spider):
        self.connection.close()
    
    def process_item(self, item, spider):
        adapter = ItemAdapter(item)
        
        # データベースに挿入
        self.cursor.execute('''
            INSERT INTO items (spider_name, title, author, price, data)
            VALUES (?, ?, ?, ?, ?)
        ''', (
            spider.name,
            adapter.get('title', ''),
            adapter.get('author', ''),
            adapter.get('price', 0.0),
            json.dumps(dict(item), ensure_ascii=False)
        ))
        self.connection.commit()
        
        return item
