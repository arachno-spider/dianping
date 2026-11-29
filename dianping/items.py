"""大众点评会员 / 点评数据模型。"""

import scrapy


class MemberItem(scrapy.Item):
    source = scrapy.Field()
    url = scrapy.Field()
    consumer_name = scrapy.Field()
    location = scrapy.Field()
    contribution = scrapy.Field()
    empirical = scrapy.Field()
    record_data = scrapy.Field()
    lastlogon = scrapy.Field()
    label = scrapy.Field()
    gender = scrapy.Field()


class ReviewItem(scrapy.Item):
    source = scrapy.Field()
    url = scrapy.Field()
    consumer_name = scrapy.Field()
    shop_name = scrapy.Field()
    shop_url = scrapy.Field()
    shop_location = scrapy.Field()
    review_date = scrapy.Field()
    reviews = scrapy.Field()
    review_count = scrapy.Field()
