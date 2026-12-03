import re
from crawler2 import crawl

pages = {}
url = ""

# clean the raw text
crawl()
clean_text = set(re.findall(r'\w+', pages.lower()))

# iterate through every word to have each as a key for the dictionary
for text in clean_text:
    if text not in pages:
        pages[text] = []
    pages[text].append(url)

def search():
    word_search = input()
    search = [url for url in pages if word_search in pages]
    return search
search()