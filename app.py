from flask import Flask, request, render_template
from search_test import searching

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/search")
def search():
    search_word = request.args.get("q")

    results = searching(search_word)
    print(f"results:{results}")

    return render_template("search.html", title=search_word, results=results)

if __name__ == "__main__":
    app.run(debug=True)