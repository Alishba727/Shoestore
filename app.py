from flask import Flask, render_template

app = Flask(__name__)

# Sample products
products = [
    {"name": "Running Shoes", "price": "$50"},
    {"name": "Sneakers", "price": "$60"},
    {"name": "Boots", "price": "$80"},
    {"name": "Sandals", "price": "$30"}
]

@app.route("/")
def home():
    return render_template("index.html", products=products)

@app.route("/product/<name>")
def product(name):
    for p in products:
        if p["name"] == name:
            return render_template("product.html", product=p)
    return "Product not found", 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)