import requests
import re
from bs4 import BeautifulSoup
from urllib.parse import urldefrag, urljoin, urlparse
from whoosh.index import create_in
from whoosh.fields import *
from whoosh.qparser import QueryParser

root = "https://www.jedipedia.net/wiki/Jedipedia:Hauptseite"
server = "https://www.jedipedia.net"
agenda = [root]

visited = set()

# copied from example file for woosh library, ix is the index where woosh saves the data
schema = Schema(url=ID(stored=True), content=TEXT(stored=True))
ix = create_in("indexdir", schema)
writer = ix.writer()

while agenda:
    url = agenda.pop()

    if url in visited:
        continue
    visited.add(url)

    # Get the page
    r = requests.get(
        url,
        headers={"User-Agent": "TestCrawler/1.0"},
        timeout=15,
    )

    # Check the status code and skip if not 200 OK
    #print("Get", r.status_code, r.url)
    if r.status_code != 200:
        continue

    # only HTML
    if "text/html" not in r.headers.get("Content-Type", ""):
        continue

    # Parse page & find all links
    soup = BeautifulSoup(r.content, "html.parser")
    #print(soup)

    # get the text from the website
    raw_text = soup.get_text(separator=' ', strip=True)

    # replaced dictionary with woosh library
    writer.add_document(url=url, content=raw_text) # woosh already cleans the text
    
    for link in soup.select("a[href]"):
    
        # Get the absolute URL of the link, and remove any fragment (the part after #)
        target, _ = urldefrag(urljoin(r.url, link["href"]))
        if urlparse(target).netloc == urlparse(server).netloc: #compare only server adress
            if not target.startswith(server + "/w/index.php?"): #reduction of targets, excluding unnecessary pages
                if target not in visited and target not in agenda: #output and append only pages that havent been visited before
                    agenda.append(target)
                    print("Found ", target)


# write the index to the disk
writer.commit()

# Retrieving data
with ix.searcher() as searcher:
    # find entries with the words 'first' AND 'last'
    query = QueryParser("content", ix.schema).parse(input("Enter word: "))
    results = searcher.search(query)

    # print all results
    for r in results:
        print(r)