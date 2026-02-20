from flask import Flask, render_template, request, redirect
from pymongo import MongoClient
from dotenv import load_dotenv
import os
import json


# Load non-confidential config
with open("config.json") as f:
    config = json.load(f)

app = Flask(__name__)

# MongoDB connection
mongo_uri = os.getenv("MONGO_URI")
db_name = os.getenv("DB_NAME")

print("Mongo URI:", mongo_uri)
print("DB Name:", db_name)

client = MongoClient(mongo_uri)
db = client[db_name]
products = db["products"]

@app.route("/")
def index():
    all_products = list(products.find())
    return render_template(
        "index.html",
        products=all_products,
        currency=config["currency"]
    )

@app.route("/add_product", methods=["POST"])
def add_product():
    name = request.form.get("name")
    price = float(request.form.get("price"))
    products.insert_one({"name": name, "price": price})
    return redirect("/")

#  Health endpoint
@app.route("/health")
def health():
    return {"status": "healthy"}, 200

#  Status endpoint
@app.route("/status")
def status():
    return {
        "app": config["app_name"],
        "version": config["version"],
        "environment": os.getenv("APP_ENV")
    }, 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
