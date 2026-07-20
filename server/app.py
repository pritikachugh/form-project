import os
import certifi  # <-- Add this import
from flask import Flask, render_template
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

# <-- Update this line to add tlsCAFile
client = MongoClient(os.getenv("MONGO_URI"), tlsCAFile=certifi.where()) 
db = client["formapp"]

from routes.user_routes import user_bp
app.register_blueprint(user_bp)

@app.route("/")
def home():
    return "Server is running"

@app.route("/form")
def form_page():
    return render_template("index.html")

if __name__ == "__main__":
    print("Testing MongoDB connection...")
    print(client.admin.command("ping"))
    app.run(debug=True, port=5000)