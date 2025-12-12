import telebot
import json
import os
from config import TG_BOT_TOKEN

bet = telebot.TeleBot(TG_BOT_TOKEN)

SEARCHES_FILE = "data/searches.json"

os.makedirs("data", exist_ok = True)

def load_searches():
	if os.path.exists(SEARCHES_FILE):
		with open(SEARCHES_FILE, "r", encoding="utf-8") as f:
			return set(json.load(f))
	return set()

def save_searches(searches):
	with open(SEARCHES_FILE, "w", encoding="utf-8") as f:
		json.dump(list(searches), f, ensure_ascii=False, indent=2)

@bot.message_handler(commands=["start"])
def send_welcome(message):
	bot.reply_to(message, 
		"🤖 Привет! Я — Avito-sniper 🔍\n"
		"Отправь /search бренд — и я буду искать новые объявления.\n"
        "Пример: /search zara"
	)

@bot.message_handler(commands=["search"])
def add_search(message):
	brand = message.text.replace("/search", "", 1).strip()
	if not brand:
		bot.reply_to(message, 
			"❌ Укажи бренд после /search\nПример: /search zara"
		)
		return
	searches = load_searches()
	searches.add(brand.lower())
	save_searches(searches)

	bot.reply_to(message, 
		f"✅ Добавлен поиск: *{brand}*\nЯ начну мониторить!", 
		parse_mode="Markdown"
	)

@bot.message_handler(commands=["mysearches"])
def list_searches(message):
	searches = load_searches()
	if searches:
		text = "🔍 Твои поиски:\n" + "\n".join(f"• {s}" for s in sorted(searches))
	else:
		text = "📭 Нет активных поисков. Добавь через /search"
	bot.reply_to(message, text)

@bot.message_handler(commands=["remove"])
def remove_search(message):
	brand = message.text.replace("/remove", "", 1).strip()\
	if not brand:
		bot.reply_to(message, 
			"❌ Укажи бренд после /remove\nПример: /remove zara"
		)
		return

	searches = load_searches()
	brand_lower = brand.lower()
	if brand_lower in searches:
		searches.remove(brand_lower)
		save_searches(searches)
		bot.reply_to(message, 
			f"🗑 Удалён поиск: *{brand}*", 
			parse_mode="Markdown"
		)
	else:
		bot.reply_to(message, 
			f"⚠️ Поиск '{brand}' не найден. Проверь /mysearches"
		)

def start_bot():
	print("🚀 Telegram-бот запущен. Нажми /start в чате.")
    bot.polling(none_stop=True)
