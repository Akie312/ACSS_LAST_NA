from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello from Railway!"

port = os.environ.get("PORT", 3000)
app.run(host="0.0.0.0", port=port)