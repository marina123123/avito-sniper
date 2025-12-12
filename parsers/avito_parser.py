import requests
from bs4 import BeautifulSoup
from config import BASE_URL, HEADERS, CACHE_FILE, TEST_MODE

def fetch_page(search_url: str) -> str:
    if TEST_MODE:
        with open("avito.html", mode="r", encoding="utf-8") as f:
            response = f.read()
        return response
    else:
        try:
            response = requests.get(search_url, headers=HEADERS)
            response.raise_for_status()
            print("Запрос выполнен успешно!")
            with open("avito.html", "w", encoding="utf-8") as f:
                f.write(response.text)
        except requests.exceptions.HTTPError as e:
            print(f"Произошла ошибка HTTP: {e}")
        except requests.exceptions.RequestException as e:
            print(f"Произошла другая ошибка: {e}")
        return response.text

def parse_items(html: str, id: str) -> list[dict]:
    soup = BeautifulSoup(html, "html.parser")
    try:
        parent_container = soup.find("div", attrs={"data-marker": "catalog-serp"})
        items = parent_container.find_all("div", attrs={"data-marker": "item"})
    except Exception as e:
        print(f"Ошибка при попытке достать спискок объявлений: {e}.")
    results = []

    for i, item in enumerate(items):
        try:
            title_tag = item.find(attrs={"data-marker": "item-title"})
            title = title_tag.get_text(strip=True)
            href = title_tag.get("href", "")
            desc_tag = (
                item.find("div", class_ = "iva-item-bottomBlock-VewGa")\
                .find("div", class_="iva-item-ivaItemRedesign-QmNXd").\
                find("p")
                )
            desc = desc_tag.get_text(strip=True)
            all_li = item.select('[data-marker^="slider-image/image-"]')
            img_urls = []
            for li in all_li:
                img_url = li['data-marker'].strip().replace("slider-image/image-", "")
                img_urls.append(img_url)
            results.append({
                "title": title,
                "url": "https://www.avito.ru" + href, 
                "description": desc, 
                "img_urls": img_urls,
                "raw_html": str(item),
                "id": f"{id}_ad{i+1:02}" 
                })
        except Exception as e:
            print(f"Ошибка при обработке объявления: {e}.")
            continue

    return results

def get_new_items(search_id: str, brand: str = "") -> list[dict]:
    if brand:
        search_url = f"{BASE_URL}?q={brand.replace(' ', '+')}&s=104"
    else:
        return
    print(search_url)
    html = fetch_page(search_url)
    return parse_items(html, search_id)
