# dianping

本地生活垂直爬虫（Scrapy 2.x）。由原 `dazhong`（2016 年，Scrapy 1.4 + MySQL + Python 2）重命名并重写，
用于以后抓取大众点评类站点。页面结构变化只需改 `dianping/parsers.py`。

- spider：`member` —— 会员主页（基础资料）+ `/reviews`（点评列表）；
- 结果**每次运行覆盖**写入 `./data/<spider>.jsonl`（可用 `DIANPING_OUT_DIR` 改目录）；
- 旧代码（`dazong` 包）保留在 git 历史中。

## 安装

```bash
python3.11 -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
pip install -e . --no-deps --no-build-isolation
```

## 运行

```bash
scrapy crawl member -a start_url="https://www.dianping.com/member/6911699"
scrapy list
```

需要断点续跑/跨运行去重时加 `-s JOBDIR=.scrapy/member`（此时保留已有输出并追加）。

## 数据字段

- `MemberItem`：`consumer_name, location, contribution, empirical, record_data, lastlogon, label, gender, url`
- `ReviewItem`：`consumer_name, shop_name, shop_url, shop_location, review_date, reviews, review_count, url`

`review_count` 优先取页面上的“共 N 条点评”总数；没有总数时退回当前页解析到的条数。

## 新增一个本地生活站点

1. `dianping/parsers.py` 加纯函数解析；
2. `dianping/spiders/<site>.py` 写 spider；
3. `tests/test_parsers.py` 用页面 fixture 补单测，`tests/test_spiders.py` 补主页 → 点评页/0 条保护测试。

## 现状说明

- 大众点评有较强的登录/验证码风控，原项目靠 Cookie 与低速抓取；这里默认并发 2、延迟 3s；
- 解析器基于 2016 年会员页结构，实际使用前需核对页面；
- 会员主页解析为空、或页面返回 403/404 时会主动 `CloseSpider`；
- 项目只抓会员主页与点评列表，粉丝/关注/签到等旧功能未迁移。

## 测试与 CI

```bash
pytest -q     # 解析层 + pipeline + spider
scrapy list
```

CI：`.github/workflows/ci.yml`（Python 3.11/3.12/3.13，`ruff` + `pytest --cov`）。
