import threading
import time
import datetime
import os
from parsers.avito_parser import get_new_items
from filters.description_filter import filter_items
from notifiers.telegram_notifier import send_message
from notifiers.telegram_bot import start_bot, load_searchers
from utils.image_downloader import download_images
from config import CHECK_INTERVAL


def run():
	now = datetime.datetime.now()
	now = now.strftime("%Y-%m-%d_%H:%M")
	print("Проверяю Avito...")
	items = get_new_items(now)
	print(f"❗Найдено {len(items)} объявлений")
	relevant = filter_items(items)
	print(f"✅ Подходящих {len(relevant)}")
	send_message(f"<b>{now}</b>\n")
	for i, item in enumerate(relevant):
		local_paths = download_images(item["img_urls"], item["id"])
		msg = (
			f"🎯 {i+1:02}. <b>{item['title']}</b>\n"
			f"🔗 {item['url']}\n"
			f"📸 Фото: {len(local_paths)} шт.\n"
			f"📝 {item['description']}"
		)
		send_message(msg)


def monitoring_job():
	print("🔍 Фоновый мониторинг запущен...")
	while True:
		try:
			searchers = load_searchers()
			if not searchers:
				print("📭 Нет активных поисков. Жду...")
				time.sleep(60)
				continue

			now = datetime.datetime.now()
			now = now.strftime("%Y-%m-%d_%H:%M")
			send_message(f"🕒 {now}\n🔍 Проверка по {len(searches)} поисков")

			for brand in searchers:
				try:
					items = get_new_items(now, brand)
					print(f"❗Найдено {len(items)} объявлений")
					relevant = filter_items(items)
					print(f"✅ Подходящих {len(relevant)}")

					send_message(f"<b>{now}</b>\n")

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
					print(f"❌ Ошибка для {url}: {e}")
                    send_message(f"⚠️ Ошибка при проверке:\n{url}\n{e}")

   			print(f"✅ Цикл завершён. Жду {CHECK_INTERVAL} мин...")
   			time.sleep(CHECK_INTERVAL * 60)

   		except Exception as e:
   			print(f"🚨 Критическая ошибка в мониторинге: {e}")
            time.sleep(60)

if __name__ == "__main__":
	print("🚀 Запуск Авито-снайпера...")
	os.makedirs("data", exist_ok = True)
	monitoring_thread = threading.Thread(target=monitoring_job, daemon=True)
	monitoring_thread.start()

	print("🤖 Запуск Telegram-бота...")
	start_bot()
