from whoosh import index
from whoosh.qparser import QueryParser
from whoosh import scoring

def searching(search_word):
    ix = index.open_dir("indexdir")

    w = scoring.BM25F(B=0.75, content_B=1.0, K1=1.5)

    with ix.searcher(weighting=w) as s:
        query = QueryParser("content", ix.schema).parse(search_word)

        results = s.search(query, limit=None)

        results_list = []

        for result in results:
            results_list.append({
                "title": result["title"],
                "url": result["url"],
                "content": result["content"]
            })

        return results_list