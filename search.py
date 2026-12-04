from whoosh import index
from whoosh.qparser import QueryParser

def searching(search_word):
    print("SEARCH.PY WIRD AUSGEFÜHRT")
    ix = index.open_dir("indexdir")

    with ix.searcher() as s:
        query = QueryParser("content", ix.schema).parse(search_word)

        results = s.search(query)

        results_list = []

        for result in results:
            results_list.append({
                #"title": result["title"]
                "url": result["url"],
                "content": result["content"]
            })

        return results_list