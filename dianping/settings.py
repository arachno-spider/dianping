BOT_NAME = "dianping"

SPIDER_MODULES = ["dianping.spiders"]
NEWSPIDER_MODULE = "dianping.spiders"

ROBOTSTXT_OBEY = False

CONCURRENT_REQUESTS = 2
DOWNLOAD_DELAY = 3.0
AUTOTHROTTLE_ENABLED = True
AUTOTHROTTLE_TARGET_CONCURRENCY = 1.0

USER_AGENT = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
)

ITEM_PIPELINES = {
    "dianping.pipelines.DuplicateFilterPipeline": 100,
    "dianping.pipelines.JsonLinesPipeline": 300,
}

FEED_EXPORT_ENCODING = "utf-8"
LOG_LEVEL = "INFO"
