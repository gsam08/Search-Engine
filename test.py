import requests
import os, os.path
from bs4 import BeautifulSoup
from urllib.parse import urldefrag, urljoin, urlparse
from whoosh.index import create_in
from whoosh.fields import *

import datetime
import dateparser # Das musst du installieren: pip install dateparser
import re

root = "https://www.jedipedia.net/wiki/Jedipedia:Hauptseite"
server = "https://www.jedipedia.net"
agenda = [root]

visited = set()

# copied from example file for woosh library, ix is the index where woosh saves the data
schema = Schema(url=ID(stored=True), title=TEXT(stored=True), content=TEXT(stored=True), date=DATETIME(stored=True))

# create an index if it does not exist already
if not os.path.exists("indexdir"):
    os.mkdir("indexdir")

ix = create_in("indexdir", schema)
writer = ix.writer()

MAX_PAGES = 100 # limit hinzugefügt, um erstmal zu schauen

while agenda:

    if len(visited) >= MAX_PAGES:
        break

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

    extracted_date = datetime.datetime.now() # Standardwert (Fallback)
            
    date_pattern = r'(\d{1,2}\.\s?[a-zA-ZäöüÄÖÜ]+\s\d{4}|\d{2}\.\d{2}\.\d{4})'
    match = re.search(date_pattern, soup.get_text())
            
    if match:
        date_str = match.group(0)
        parsed_date = dateparser.parse(date_str) 
        if parsed_date:
            extracted_date = parsed_date

    # replaced dictionary with woosh library
    writer.add_document(url=url, title=title, content=raw_text, date=extracted_date) # woosh already cleans the text

    for link in soup.select("a[href]"):

        # Get the absolute URL of the link, and remove any fragment (the part after #)
        target, _ = urldefrag(urljoin(r.url, link["href"]))
        if urlparse(target).netloc == urlparse(server).netloc: #compare only server adress
            if not target.startswith(server + "/w/") and not target.startswith(server + "/wiki/Kategorie:") and not target.startswith(server + "/wiki/Benutzer") and not target.startswith(server + "/wiki/Spezial:") and not target.startswith(server + "/wiki/Jedipedia:") and not target.startswith(server + "/wiki/Datet:")and not target.startswith(server + "/wiki/Diskussion:") and not target.endswith(".jpg"): #reduction of targets, excluding unnecessary pages
                if target not in visited and target not in agenda: #output and append only pages that havent been visited before
                    agenda.append(target)
                    print("Found ", target)


# write the index to the disk
writer.commit()