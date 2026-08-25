

import feedparser
import time

feed=feedparser.parse("http://www.cumhuriyet.com.tr/rss/son_dakika.xml")

print("Number of RSS posts:",len(feed.entries),"\n")

while True:
    print("###### Begin Feed ######\n\n")

    for post in feed.entries:
        print(post.title,":\n",post.link,"\n\n")

    print("###### End Feed ######\n\n")
    time.sleep(30)