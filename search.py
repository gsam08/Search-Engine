from whoosh import index
from whoosh.qparser import QueryParser
from whoosh import scoring

def searching(search_word):
    ix = index.open_dir("indexdir")

    w = scoring.BM25F(B=0.5, content_W=1.0, title_W=4.0, K1=1.5, title_B=1, content_B=0.75)

    with ix.searcher(weighting=w) as s:
        query = QueryParser("content", ix.schema).parse(search_word)

        results = s.search(query, limit=None)

        results_list = []

        for result in results:

            # include that the the content in the app gets portrayed depending the searched word
            shown_content = result.highlights("content", top=1)

            results_list.append({
                "title": result["title"],
                "url": result["url"],
                "content": result["content"],
                "shown_content": shown_content,
                "score": result.score # not in indexer, so we need .score
            })

        return results_list