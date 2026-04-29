import scrapy
from scrpy.reying.reying.items import ReyingItem

class ReYingSpider(scrapy.Spider):
    name = "re_ying"
    #allowed_domains = ["movie.douban.com"]
    start_urls = ["https://movie.douban.com/review/best/"]

    def parse(self, response):
        print("状态码:", response.status)
        for item in response.xpath('//div[@data-cid]'):
            comment=ReyingItem()
            comment["title"]= item.xpath('.//h2/a/text()').get()
            comment["author"]=item.xpath('.//header[@class="main-hd"]/a[@class="name"]/text()').get()
            comment["date"]=item.xpath('.//span[@class="main-meta"]/text()').get()
            yield comment
        new_page=response.xpath('//span[@class="next"]/a/@href').get()
        if new_page:
            yield response.follow(new_page,callback=self.parse)