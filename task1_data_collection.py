import requests
import json
import time
import os
from datetime import datetime

# base API config
BASE_URL = "https://hacker-news.firebaseio.com/v0"
HEADERS = {"User-Agent": "TrendPulse/1.0"}
MAX_PER_CATEGORY = 25

# keyword mapping for categories
CATEGORIES = {
    "technology": ["ai", "software", "tech", "code", "computer", "data", "cloud", "api", "gpu", "llm"],
    "worldnews": ["war", "government", "country", "president", "election", "climate", "attack", "global"],
    "sports": ["nfl", "nba", "fifa", "sport", "team", "player", "league", "championship"],
    "science": ["research", "study", "space", "physics", "biology", "discovery", "nasa", "genome"],
    "entertainment": ["movie", "film", "music", "netflix", "game", "book", "show", "award", "streaming"]
}


# decide which category a title belongs to
def get_category(title):
    title_lower = title.lower()

    for category, keywords in CATEGORIES.items():
        for keyword in keywords:
            if keyword in title_lower:
                return category

    return None  # no match found


# fetch top story IDs
def fetch_top_story_ids():
    url = f"{BASE_URL}/topstories.json"

    try:
        response = requests.get(url, headers=HEADERS, timeout=5)
        response.raise_for_status()
        return response.json()[:500]
    except requests.exceptions.RequestException as e:
        print("Error fetching top stories:", e)
        return []


# fetch individual story details
def fetch_story_details(story_id):
    url = f"{BASE_URL}/item/{story_id}.json"

    try:
        response = requests.get(url, headers=HEADERS, timeout=5)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Skipping story {story_id} due to error:", e)
        return None


def main():
    story_ids = fetch_top_story_ids()

    if not story_ids:
        print("No story IDs found. Exiting...")
        return

    collected_stories = []
    category_counts = {cat: 0 for cat in CATEGORIES}

    # loop category-wise (as required)
    for category in CATEGORIES:
        print(f"\nCollecting {category} stories...")

        for story_id in story_ids:
            if category_counts[category] >= MAX_PER_CATEGORY:
                break

            story = fetch_story_details(story_id)

            # sometimes API gives None or incomplete data
            if not story:
                continue

            title = story.get("title", "")
            if not title:
                continue

            assigned_category = get_category(title)

            if assigned_category != category:
                continue

            # build structured data
            story_data = {
                "post_id": story.get("id"),
                "title": title,
                "category": category,
                "score": story.get("score", 0),
                "num_comments": story.get("descendants", 0),
                "author": story.get("by", "unknown"),
                "collected_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }

            collected_stories.append(story_data)
            category_counts[category] += 1

        # required delay after each category
        time.sleep(2)

    # create data folder if not exists
    if not os.path.exists("data"):
        os.makedirs("data")

    filename = f"data/trends_{datetime.now().strftime('%Y%m%d')}.json"

    # save JSON file
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(collected_stories, file, indent=4)

    print(f"\nCollected {len(collected_stories)} stories.")
    print(f"Saved to {filename}")


if __name__ == "__main__":
    main()