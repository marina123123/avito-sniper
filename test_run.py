import sys
import datetime
from parsers.avito_parser import get_new_items
from filters.description_filter import filter_items
from notifiers.telegram_notifier import send_message
from utils.image_downloader import download_images

def test_run(brand: str):
    print(f"🧪 Тестовый запуск для: {brand}")
    now = datetime.datetime.now()
    now = now.strftime("%Y-%m-%d_%H:%M")
    try:
        items = get_new_items(now, brand)
        print(f"❗Найдено {len(items)} объявлений")
        relevant = filter_items(items)
        print(f"✅ Подходящих {len(relevant)}")

        send_message(f"🧪 ТЕСТ: {brand} | {now}\nНайдено: {len(relevant)}")
        for item in relevant:
            local_paths = download_images(item["img_urls"], item["id"])
            msg = (
                f"🎯 <b>{item['title']}</b>\n"
                f"📸 Фото: {len(local_paths)} шт.\n"
                f"🔗 {item['url']}\n"
                f"📝 {item['description'][:100]}"
            )
            send_message(msg)
    except Exception as e:
        print(f"❌ Ошибка: {e}")
    	# send_message(f"⚠️ ТЕСТ: ошибка\n{e}")

if __name__ == "__main__":
    brand = sys.argv[1]
    test_run(brand)
