from flask import Flask
import random

app = Flask(__name__)

QUOTES = [
    {"quote": "Great things are done by a series of small things brought together.", "author": "Vincent van Gogh"},
    {"quote": "The secret of getting ahead is getting started.", "author": "Mark Twain"},
    {"quote": "It always seems impossible until it's done.", "author": "Nelson Mandela"},
    {"quote": "Believe you can and you're halfway there.", "author": "Theodore Roosevelt"}
]

@app.route("/")
def home():
    return {
        "message": "Quote API is running",
        "endpoints": ["/random", "/health"]
    }

@app.route("/random")
def random_quote():
    return random.choice(QUOTES)

@app.route("/health")
def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)