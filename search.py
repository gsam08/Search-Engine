from whoosh import index
from whoosh.qparser import QueryParser
from whoosh import scoring
from whoosh.highlight import ContextFragmenter, HtmlFormatter, Highlighter

def searching(search_word, sort_by_date=False):
    ix = index.open_dir("indexdir")
    
    # using BM25F scorer from Whoosh to sort search results by relevance
    w = scoring.BM25F(B=0.5, content_W=1.0, title_W=5.0, K1=1.5, title_B=1, content_B=0.75)

    # searching for the search_word in the content of the Whoosh indexer
    with ix.searcher(weighting=w) as s:
        query = QueryParser("content", ix.schema).parse(search_word)

        #sorting search results by date
        if sort_by_date:
            results = s.search(
                query,
                sortedby="date",
                reverse=True, # last edited first
                limit=None, # disabling limit of 10
                terms=True # needed for highlighter
            )
        else:
            results = s.search(query, limit=None, terms=True) 

        # extracting snippits of sentences around search word, highlighting search word
        results.highlighter = Highlighter(
            fragmenter=ContextFragmenter(maxchars=500),
            formatter=HtmlFormatter()
        )

        # store all results in list
        results_list = [] 
        for result in results:
            
            # include that the the content in the app gets portrayed depending the searched word
            shown_content = result.highlights("content")

            results_list.append({
                "title": result["title"],
                "url": result["url"],
                #"content": result["content"],
                "shown_content": shown_content,
                "score": result.score, # not in indexer, so we need .score
                "date": result["date"]
            })

        return results_list