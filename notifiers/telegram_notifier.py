import requests
import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("TG_BOT_TOKEN")
CHAT_ID = os.getenv("TG_CHAT_ID")

def send_message(text: str):
	url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
	payload = {
		"chat_id": CHAT_ID, 
		"text": text, 
		"parse_mode": "HTML",
		"disable_web_page_preview": True
	}
	try:	
		response = requests.post(url, json=payload)
		response.raise_for_status()
	except Exception as e:
		print(f"Ошибка отправки в Telegram: {e}")