
from collections import deque, Counter
from datetime import datetime, timedelta
import re

posts = deque()


def add_post(text, timestamp):
    timestamp = datetime.strptime(timestamp, "%Y-%m-%d %H:%M")

    hashtags = re.findall(r"#\w+", text.lower())

    posts.append((timestamp, hashtags))

    remove_expired(timestamp)

    display_trending(timestamp)


def remove_expired(current_time):
    window_start = current_time - timedelta(minutes=60)

    while posts and posts[0][0] < window_start:
        posts.popleft()


def display_trending(current_time):
    remove_expired(current_time)

    hashtag_count = Counter()

    for timestamp, hashtags in posts:
        hashtag_count.update(hashtags)

    top_five = hashtag_count.most_common(5)

    print("\nTop 5 Trending Hashtags:")

    for hashtag, count in top_five:
        print(hashtag, ":", count)


while True:
    text = input("\nEnter post (or exit): ")

    if text.lower() == "exit":
        break

    timestamp = input("Enter timestamp (YYYY-MM-DD HH:MM): ")

    add_post(text, timestamp)
