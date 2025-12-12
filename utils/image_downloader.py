import os
import requests
from urllib.parse import urlparse

def download_images(image_urls: list, base_name: str) -> list:
	os.makedirs("photos", exist_ok = True)
	local_paths = []

	headers = {
		"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
	}

	for i, url in enumerate(image_urls):
		try:
			response = requests.get(url, headers = headers, timeout = 10)
			if response.status_code == 200:
				ext = ".jpg"
				filename = f"{base_name}_{i+1:02}{ext}"
				filepath = os.path.join("photos", filename)

				with open(filepath, "wb") as f:
					f.write(response.content)
				local_paths.append(filepath)
				print(f"✅ {filename} ({len(response.content)//1024} КБ)")
			else:
				print(f"❌ {url} → {response.status_code}")
		except Exception as e:
			print(f"⚠️ Ошибка {url}: {e}")
	return local_paths
