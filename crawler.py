import requests
import os, os.path
from bs4 import BeautifulSoup
from urllib.parse import urldefrag, urljoin, urlparse
from whoosh.index import create_in
from whoosh.fields import *

# Our website, we choose to crawl: Jedipedia (a german website containing many information about the star wars universe)
root = "https://www.jedipedia.net/wiki/Jedipedia:Hauptseite"
server = "https://www.jedipedia.net"

# start at Hauptseite (main page)
agenda = [root]

visited = set()

# copied from example file for woosh library, ix is the index where woosh saves the data
schema = Schema(url=ID(stored=True), title=TEXT(stored=True), content=TEXT(stored=True))

# create an index if it does not exist already
if not os.path.exists("indexdir"):
    os.mkdir("indexdir")

ix = create_in("indexdir", schema)
writer = ix.writer()

MAX_PAGES = 10000 # add limit, to try crawler; full crawl needs to much time

while agenda:

    if len(visited) >= MAX_PAGES:
        break
        
    # remove visited urls from agenda (pages top crawl) and add them to visited, to not crawl them again
    url = agenda.pop()
    if url in visited:
        continue
    visited.add(url)

    try:
        # Get the page
        r = requests.get(
            url,
            headers={"User-Agent": "JediCrawler/1.0"},
            timeout=15,
        )

    except Exception as e:
        print(f"  Error {url}: {e}")
        continue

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

    # get the title and content from the website
    raw_text = soup.get_text(separator=' ', strip=True)
    title = soup.title.get_text(strip=True).split("– Jedipedia.net")[0] if soup.title else None

    # replaced dictionary with woosh library
    writer.add_document(url=url, title=title, content=raw_text) # woosh already cleans the text

    for link in soup.select("a[href]"):

        # Get the absolute URL of the link
        target, _ = urldefrag(urljoin(r.url, link["href"]))
        if urlparse(target).netloc == urlparse(server).netloc: # compare only server adress
            if not target.startswith(server + "/w/") and not target.startswith(server + "/wiki/Kategorie:") and not target.startswith(server + "/wiki/Benutzer") and not target.startswith(server + "/wiki/Spezial:") and not target.startswith(server + "/wiki/Jedipedia:") and not target.startswith(server + "/wiki/Vorlage") and not target.startswith(server + "/wiki/Datei")and not target.startswith(server + "/wiki/Diskussion:") and not target.endswith(".jpg"): #reduction of targets, excluding unnecessary pages
                if target not in visited and target not in agenda: #output and append only pages that havent been visited before
                    agenda.append(target)
                    print("Found ", target)


# write the index to the disk
writer.commit()
