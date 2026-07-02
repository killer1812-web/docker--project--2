from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "🚀 Flask + MySQL Project is Running!"

@app.route("/about")
def about():
    return "This is Project 2"

@app.route("/health")
def health():
    return {
        "status": "Running",
        "application": "Flask",
        "version": "1.0"
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
