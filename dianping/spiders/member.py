import scrapy
from scrapy.exceptions import CloseSpider

from dianping.items import MemberItem, ReviewItem
from dianping.parsers import parse_member, parse_reviews


class MemberSpider(scrapy.Spider):
    """大众点评会员主页 + 点评列表。用 -a start_url=... 指定会员主页。"""

    name = "member"
    allowed_domains = ["dianping.com"]
    handle_httpstatus_list = [403, 404]

    def __init__(self, start_url: str | None = None, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.start_urls = [start_url] if start_url else []

    def start_requests(self):
        if not self.start_urls:
            self.logger.warning("未指定会员主页，请用 -a start_url=https://www.dianping.com/member/xxx")
            return
        for url in self.start_urls:
            yield scrapy.Request(url, callback=self.parse)

    def parse(self, response):
        if response.status in (403, 404):
            raise CloseSpider(f"大众点评页面被拦截或不存在：HTTP {response.status}")

        if "/reviews" in response.url:
            yield ReviewItem(source="dianping", url=response.url, **parse_reviews(response.text))
            return

        member = parse_member(response.text)
        if not any(member.values()):
            raise CloseSpider("会员主页未解析到数据，可能被登录/验证码拦截或选择器已失效")
        yield MemberItem(source="dianping", url=response.url, **member)

        base = response.url.split("?")[0].rstrip("/")
        yield scrapy.Request(f"{base}/reviews", callback=self.parse)
