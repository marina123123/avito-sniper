# Впоследствии конфиг нужно будет расширить, сделать структуру фильтров, как у Авито
SEARCH_URL = "https://www.avito.ru/all/odezhda_obuv_aksessuary/zhenskaya_odezhda/platya/massimo_dutti-ASgBAgICA0SmAeiBiwPeAtYL5I4OkprOAQ?cd=1&s=104"
BASE_URL = "https://www.avito.ru/all/odezhda_obuv_aksessuary/zhenskaya_odezhda-ASgBAgICAUTeAtYL"

HEADERS = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        "Accept-Language": "ru-RU,ru;q=0.9,en-US;q=0.8,en;q=0.7",
        "Referer": "https://www.avito.ru/",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
        "Accept-Encoding": "gzip, deflate, br"
    }

CACHE_FILE = "avito.html"

GOOD_PHRASES = ["не носил", "не ношен", "с бирками", "оригинал", "новая", "новое"]
BAD_PHRASES = ["дыр", "пятн", "рван", "носк", "дефект", "нюанс"]

REQUIRED_BRANDS = ["Massimo Dutti"]

# minuts
CHECK_INTERVAL = 60

TEST_MODE = False