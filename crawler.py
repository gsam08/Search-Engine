import requests
import os, os.path
from bs4 import BeautifulSoup
from urllib.parse import urldefrag, urljoin, urlparse
from whoosh.index import create_in
from whoosh.fields import *
import re
from datetime import datetime


# Our website, we choose to crawl: Jedipedia (a german website containing many information about the star wars universe)
root = "https://www.jedipedia.net/wiki/Jedipedia:Hauptseite"
server = "https://www.jedipedia.net"

# start at Hauptseite (main page)
agenda = [root]

visited = set()

# copied from example file for woosh library, ix is the index where woosh saves the data
schema = Schema(url=ID(stored=True), title=TEXT(stored=True), content=TEXT(stored=True), date=DATETIME(stored=True, sortable=True))

# create an index if it does not exist already
if not os.path.exists("indexdir"):
    os.mkdir("indexdir")

ix = create_in("indexdir", schema)
writer = ix.writer()

MAX_PAGES = 1000 # limit can be increased or decreased; full crawl needs to much time

while agenda:

    if len(visited) >= MAX_PAGES:
        break
        
    # remove visited urls from agenda (pages top crawl) and add them to visited, to not crawl them again
    url = agenda.pop(0)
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

    # define date for website
    def extract_date(soup):
        pattern = (
            r"Diese Seite wurde zuletzt am "
            r"(\d{1,2})\. "
            r"(Januar|Februar|März|April|Mai|Juni|Juli|"
            r"August|September|Oktober|November|Dezember) "
            r"(\d{4}) um \d{1,2}:\d{2} Uhr bearbeitet\."
        )

        match = re.search(pattern, raw_text)

        if not match:
            return None

        day, month, year = match.groups()

        months = {
            "Januar": 1, "Februar": 2, "März": 3,
            "April": 4, "Mai": 5, "Juni": 6,
            "Juli": 7, "August": 8, "September": 9,
            "Oktober": 10, "November": 11, "Dezember": 12
        }

        return datetime(
            int(year),
            months[month],
            int(day)
        )

    title = soup.title.get_text(strip=True).split("– Jedipedia.net")[0] if soup.title else None
    date = extract_date(soup)
    #print("Last edited:", date)

    # replaced dictionary with woosh library
    writer.add_document(url=url, title=title, content=raw_text, date=date) # woosh already cleans the text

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