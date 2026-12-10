from flask import Flask, request, render_template, redirect
from search import searching

# initialize flask app
app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/search")
def search():
    # extract search word from URL
    search_word = request.args.get("q")

    # redirect to home page when no search word input
    if not search_word or not search_word.strip():
        return redirect("/")

    # search title, content and URL for seach word
    results = searching(search_word)
    #print(f"results:{results}")

    # give seach_word and title, content and URL to the template for displaying in app; active_sort to color current page in CSS
    return render_template("search.html", title=search_word, results=results, active_sort="relevance")

@app.route("/search/date")
def search_date():
    search_word = request.args.get("q")
    results = searching(search_word, sort_by_date=True)
    return render_template("search.html", title=search_word, results=results, active_sort="date")

if __name__ == "__main__":
    # start app in debug mode 
    app.run(debug=True)