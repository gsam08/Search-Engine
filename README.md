# Search-Engine

For this search engine, we crawl the jedipedia.net server to extract titles, content, and URLs from reachable HTML pages. The crawler also stores the data in a separate index directory. To ensure that the most relevant results are displayed in the flask app, we implemented the BM25F scoring algorithm. Furthermore, we implemented highlighting to show users specific snippets of the content where their search term appears. 
To use the engine, one must run the python script app.py, after cloning the repository. If one is interested in more content from the server, one can also run the crawler.py script first with an increased MAX_PAGES limit, and then run app.py


(23.11):
- created repository + other setup
- started with the crawler.py file to crawl example website

(01.12):
- started working the in-memory index with a simple dictionary
- writing the search function to search the dictionary manually

(03.12):
- rewrote the index with the whoosh library
- started working on the flask app 
- started working on the search function with whoosh

(04.12):
- updated crawler with some constraints and crawled final index
    - added title also as variable for the index
- continued working on the front end of the flask app
    - get links and title as output
    - started working on getting some example text from content as output
- finished seach function 

(08.12):
- started designing front end with css
- added scoring for relevance to the search function
- added displaying only one relevant part of the content depending on the seach word
- setted more constraints to the crawler

(10.12):
- included date information in the crawler and on the website (sorting by date)
- finished up last changes with the design
- made everything ready for the submission





