import os
from flask import Flask
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__, static_folder="../client", static_url_path="")
client = MongoClient(os.getenv("MONGO_URI"))
db = client["formapp"]

from routes.user_routes import user_bp
app.register_blueprint(user_bp)


@app.route("/")
def home():
    return "Server is running"

if __name__ == "__main__":
    print("Testing MongoDB connection...")
    print(client.admin.command("ping"))
    app.run(debug=True, port=5000)