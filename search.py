from whoosh import index
from whoosh.fields import *
from whoosh.qparser import QueryParser
from app import search

def searching(search_word):
    
    ix = index.open_dir("indexdir")
    s = ix.searcher()

    with ix.searcher() as s:
        # find entries with the words 'first' AND 'last'
        search_word = search("q")
        results = s.search(search_word)

        # print all results
        for r in results:
            print(r)