from whoosh import index
from whoosh.qparser import QueryParser

def searching(search_word):
    
    ix = index.open_dir("indexdir")
    s = ix.searcher()

    with ix.searcher() as s:
        # find entries with the words 'first' AND 'last'
        query = QueryParser("content", ix.schema).parse(search_word)
        results = s.search(query)

        # print all results
        for r in results:
            print(r)