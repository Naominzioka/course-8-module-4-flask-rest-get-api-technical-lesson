# app.py

from flask import Flask, jsonify, request

app = Flask(__name__)

# TODO: Define mock data for a list of products
# Example: Each product should have id, name, price, and category
products = [{
    "category": "Electronics",
    "id": 1,
    "name": "Iphone",
    "price": 500.99,
    
},{
    "category": "Electronics",
    "id": 2,
    "name": "Laptop",
    "price": 560.99,
    
},
{
    "category": "Furniture",
    "id": 3,
    "name": "Sofa",
    "price": 899.99,
    
},{
    "category": "Furniture",
    "id": 4,
    "name": "Table",
    "price": 300,
    
}]

# TODO: Implement a homepage route that returns a JSON welcome message
@app.route('/')
def home():
    return jsonify({"message": "Welcome to the Product API!", "resource_endpoint": "/products"}), 200

# TODO: Implement GET /products to return all products or filter by category
@app.route('/products',methods=["GET"])
def get_products():
    category = request.args.get("category")
    name = request.args.get('name')
    if category:
        filtered = [item for item in products if item["category"] == category]
        return jsonify(filtered), 200
    if name:
        filtered = [item for item in products if name.lower() in item["name"].lower()]
        return jsonify(filtered), 200
    return jsonify(products), 200

# TODO: Implement GET /products/<id> to return a single product by ID
@app.route("/products/<int:id>", methods=["GET"])
def get_product(id):
    for p in products:
        if p["id"] == id:
            return jsonify(p), 200
    return jsonify({"message": "Product not found"}), 404

# @app.route("/products/search", methods=["GET"])
# def get_product_name():
#     name = request.args.get('name')
    
#     for p in products:
#         if p["name"].lower() == name.lower():
#             return jsonify(p), 200
#     return jsonify({"message": "Name of product not found"}), 404

if __name__ == "__main__":
    app.run(debug=True)
