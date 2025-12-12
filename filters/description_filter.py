from config import GOOD_PHRASES, BAD_PHRASES, REQUIRED_BRANDS

def analyse_item(item: dict) -> dict:
	desc = item["description"].lower()
	title = item["title"].lower()

	brand_match = any(brand in title for brand in REQUIRED_BRANDS)

	good_found = [p for p in GOOD_PHRASES if p in desc]
	bad_found = [w for w in BAD_PHRASES if w in desc]

	# is_relevant = brand_match and good_found and not bad_found
	is_relevant = good_found
	# is_relevant = True

	return {
		"is_relevant": is_relevant,
		"reasons": {
			"brand_match": brand_match,
			"good_signals": good_found,
			"bad_signals": bad_found
		}
	}

def filter_items(items: list[dict]) -> list[dict]:
	result = []
	for item in items:
		analysis = analyse_item(item)
		if analysis["is_relevant"]:
			result.append({**item, "analysis": analysis})
	return result