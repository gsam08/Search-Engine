from flask import Flask, request, render_template
from search import searching

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/search")
def search():
    search_word = request.args.get("q")

    results = searching(search_word)
    for r in results:
                show= [r["url"]]
    return render_template("search.html", title=search_word, results=show)

if __name__ == "__main__":
    app.run(debug=True)