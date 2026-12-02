from flask import Flask

app = Flask(__name__)


@app.get("/")
def index():
    return "Life Tree: Hallo aus Python!"
