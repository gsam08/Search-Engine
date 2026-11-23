import requests
from bs4 import BeautifulSoup

root = "https://info.cern.ch/hypertext/WWW/TheProject.html"
server = "https://info.cern.ch"
agenda = [root]

visited = set()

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

    #only HTML
    if "text/html" not in r.headers.get("Content-Type", ""):
        continue

    # Parse the page and find all links
    soup = BeautifulSoup(r.content, "html.parser")
    #print(soup)
    for link in soup.select("a[href]"):
        target = link["href"]
        print(target)
        
        # Handle relative links
        if target.startswith("/"):
            target = server + target
        elif not target.startswith("http"):
            target = r.url.rsplit("/", 1)[0] + "/" + target

        if target.startswith(server) and target not in visited and target not in agenda:
            agenda.append(target)
            print("Found ", target)
