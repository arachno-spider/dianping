"""解析层：大众点评会员主页 / 点评列表页（选择器迁移自 2016 年旧项目）。"""

from __future__ import annotations

import re
from urllib.parse import urljoin

from bs4 import BeautifulSoup

DIANPING_BASE = "https://www.dianping.com"


def _soup(html: str) -> BeautifulSoup:
    return BeautifulSoup(html, "lxml")


def _text(node) -> str:
    return node.get_text(" ", strip=True) if node is not None else ""


def _paragraph(soup, index: int, *labels: str) -> str:
    """优先按段落里的标签文字匹配，旧页面没有标签时退回固定序号。"""
    paragraphs = soup.select("div.user-time p")
    for paragraph in paragraphs:
        text = _text(paragraph)
        if any(label in text for label in labels):
            return text
    return _text(paragraphs[index]) if index < len(paragraphs) else ""


def parse_member(html: str) -> dict:
    soup = _soup(html)
    gender_node = soup.select_one("span.user-groun i")
    return {
        "consumer_name": _text(soup.select_one("div.txt div.tit h2.name")),
        "contribution": _text(soup.select_one("div.user-time span#J_col_exp")),
        "empirical": _paragraph(soup, 1, "等级", "DP"),
        "record_data": _paragraph(soup, 2, "注册"),
        "lastlogon": _paragraph(soup, 3, "最后登录", "登录"),
        "location": _text(soup.select_one("span.user-groun")),
        "label": " ".join(_text(em) for em in soup.select("span#J_usertag em")),
        "gender": (gender_node.get("class") or [""])[0] if gender_node else "",
    }


def parse_reviews(html: str, base: str = DIANPING_BASE) -> dict:
    soup = _soup(html)
    link = soup.select_one("div.txt.J_rptlist div.tit h6 a")
    reviews = [
        re.sub(r"\s+", " ", div.get_text(" ", strip=True))
        for div in soup.select("div.mode-tc.comm-entry")
    ]
    reviews = [review for review in reviews if review]
    href = (link.get("href") or "").strip() if link else ""
    total = re.search(r"共\s*(\d+)\s*条", soup.get_text(" "))
    return {
        "consumer_name": _text(soup.select_one("div.txt div.tit h2.name")),
        "shop_name": _text(link),
        "shop_url": urljoin(base, href) if href else None,
        "shop_location": _text(soup.select_one("div.txt-c div.mode-tc.addres p")),
        "review_date": _text(soup.select_one("div.mode-tc.info span")),
        "reviews": reviews,
        "review_count": int(total.group(1)) if total else len(reviews),
    }
