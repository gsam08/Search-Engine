import requests
from bs4 import BeautifulSoup
from urllib.parse import urldefrag, urljoin, urlparse

root = "https://www.jedipedia.net/wiki/Jedipedia:Hauptseite"
server = "https://www.jedipedia.net"
agenda = [root]

visited = set()
pages = {}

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

    # clean the raw text
    clean_text = set(re.findall(r'\w+', raw_text.lower()))

    # iterate through every word to have each as a key for the dictionary
    for text in clean_text:
        if text not in pages:
            pages[text] = []
        pages[text].append(url)

    for link in soup.select("a[href]"):
    
            # Get the absolute URL of the link, and remove any fragment (the part after #)
            target, _ = urldefrag(urljoin(r.url, link["href"]))
            if urlparse(target).netloc == urlparse(server).netloc: #compare only server adress
                if not target.startswith(server + "/w/index.php?"): #reduction of targets, excluding unnecessary pages
                    if target not in visited and target not in agenda: #output and append only pages that havent been visited before
                                agenda.append(target)
                                print("Found ", target)

    print(f"Crawled {len(pages)} pages.")

