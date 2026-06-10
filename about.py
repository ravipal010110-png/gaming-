from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Welcome to My Website</h1><p>Go to /about to learn more.</p>"

@app.route("/about")
def about():
    return """
    <h1>About This Project</h1>
    <p>This is a demo website hosted on GitHub Pages / Flask.</p>
    <p>It shows how you can create a simple About page.</p>
    <p>Made with ❤️ using Python & Flask.</p>
    """

if __name__ == "__main__":
    app.run(debug=True)
