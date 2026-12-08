from flask import Flask, request, render_template
from search_test import searching

# initialize flask app
app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/search")
def search():
    # extract search word from URL
    search_word = request.args.get("q")

    # search title, content and URL for seach word
    results = searching(search_word)
    #print(f"results:{results}")

    # give seach_word and title, content and URL to the template for displaying in app
    return render_template("search.html", title=search_word, results=results)

if __name__ == "__main__":
    # start app in debug mode 
    app.run(debug=True)