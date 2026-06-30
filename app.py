from flask import Flask, request, redirect
import random
import string

app = Flask(__name__)

urls = {}

def generate():
    return ''.join(random.choices(string.ascii_letters + string.digits, k=6))

@app.route("/")
def home():
    return "Cloud URL Shortener"

@app.route("/shorten", methods=["POST"])
def shorten():
    data = request.json
    code = generate()

    urls[code] = data["url"]

    return {"short": code}

@app.route("/<code>")
def follow(code):
    if code not in urls:
        return {"error":"Not found"},404

    return redirect(urls[code])

if __name__ == "__main__":
    app.run(host="0.0.0.0")