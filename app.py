from flask import Flask, request, render_template
from whtest import whoosh_output

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/search")
def search():
    search_word = request.args.get("search")
    return render_template("search.html", title=search_word)

if __name__ == "__main__":
    app.run(debug=True)