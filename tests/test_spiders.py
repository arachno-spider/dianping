"""Spider 级测试：会员主页 -> 点评页、首页 0 条保护。"""

import pytest
from scrapy.exceptions import CloseSpider
from scrapy.http import HtmlResponse, Request
from test_parsers import MEMBER_HTML, REVIEWS_HTML

from dianping.items import MemberItem, ReviewItem
from dianping.spiders.member import MemberSpider


def make_response(url: str, body: str, status: int = 200) -> HtmlResponse:
    return HtmlResponse(
        url=url,
        body=body.encode("utf-8"),
        encoding="utf-8",
        status=status,
        request=Request(url),
    )


def test_member_page_yields_member_and_reviews_request():
    spider = MemberSpider()
    out = list(spider.parse(make_response("https://www.dianping.com/member/1", MEMBER_HTML)))

    items = [item for item in out if not isinstance(item, Request)]
    requests = [item for item in out if isinstance(item, Request)]
    assert len(items) == 1
    assert isinstance(items[0], MemberItem)
    assert items[0]["consumer_name"] == "吃货小明"
    assert len(requests) == 1
    assert requests[0].url == "https://www.dianping.com/member/1/reviews"


def test_reviews_page_yields_review_item():
    spider = MemberSpider()
    out = list(spider.parse(make_response("https://www.dianping.com/member/1/reviews", REVIEWS_HTML)))

    assert len(out) == 1
    assert isinstance(out[0], ReviewItem)
    assert out[0]["shop_name"] == "某餐厅"
    assert out[0]["review_count"] == 2


def test_empty_member_page_closes():
    spider = MemberSpider()
    with pytest.raises(CloseSpider):
        list(spider.parse(make_response("https://www.dianping.com/member/1", "<html></html>")))


def test_blocked_page_closes():
    spider = MemberSpider()
    with pytest.raises(CloseSpider):
        list(spider.parse(make_response("https://www.dianping.com/member/1", "", status=403)))
