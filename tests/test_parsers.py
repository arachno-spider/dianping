"""解析层单测：fixture 按 2016 年大众点评会员页结构编写。"""

from dianping.parsers import parse_member, parse_reviews

MEMBER_HTML = """
<div class="txt"><div class="tit"><h2 class="name">吃货小明</h2></div></div>
<div class="user-time">
  <p><span id="J_col_exp">贡献 123</span></p>
  <p>DP 等级 5</p>
  <p>注册 2015-01-01</p>
  <p>最后登录 2026-01-01</p>
</div>
<span class="user-groun"><i class="icon-female"></i>上海</span>
<span id="J_usertag"><em>吃货</em><em>摄影</em></span>
"""

REVIEWS_HTML = """
<div class="txt"><div class="tit"><h2 class="name">吃货小明</h2></div></div>
<div class="txt J_rptlist"><div class="tit"><h6><a href="/shop/123">某餐厅</a></h6></div></div>
<div class="txt-c"><div class="mode-tc addres"><p>上海市黄浦区</p></div></div>
<div class="mode-tc info"><span>2026-01-01</span></div>
<div class="mode-tc comm-entry">味道不错，环境安静。</div>
<div class="mode-tc comm-entry">甜品好吃。</div>
"""


def test_parse_member():
    member = parse_member(MEMBER_HTML)
    assert member["consumer_name"] == "吃货小明"
    assert member["contribution"] == "贡献 123"
    assert member["empirical"] == "DP 等级 5"
    assert member["record_data"] == "注册 2015-01-01"
    assert member["lastlogon"] == "最后登录 2026-01-01"
    assert member["location"] == "上海"
    assert member["label"] == "吃货 摄影"
    assert member["gender"] == "icon-female"


def test_parse_member_empty():
    member = parse_member("<html></html>")
    assert member["consumer_name"] == ""
    assert member["label"] == ""


def test_parse_reviews():
    data = parse_reviews(REVIEWS_HTML, base="https://www.dianping.com")
    assert data["consumer_name"] == "吃货小明"
    assert data["shop_name"] == "某餐厅"
    assert data["shop_url"] == "https://www.dianping.com/shop/123"
    assert data["shop_location"] == "上海市黄浦区"
    assert data["review_date"] == "2026-01-01"
    assert data["reviews"] == ["味道不错，环境安静。", "甜品好吃。"]
    assert data["review_count"] == 2


def test_parse_reviews_empty():
    data = parse_reviews("<html></html>")
    assert data["reviews"] == []
    assert data["review_count"] == 0


def test_parse_reviews_uses_total_count_when_present():
    html = REVIEWS_HTML + '<div class="total">共 12 条点评</div>'
    data = parse_reviews(html, base="https://www.dianping.com")
    assert data["review_count"] == 12
    assert len(data["reviews"]) == 2
