from flask import Flask, render_template, request, redirect, url_for, jsonify
from database import create_tables, add_product, get_products, get_total_products, delete_product, update_product, get_product_by_id, add_sale, get_total_sales, get_sales, add_customer, get_customers, add_udhaar, get_total_udhaar, pay_udhaar

app = Flask(__name__)

@app.route("/api/total-products")
def total_products_api():

    total = get_total_products()

    return jsonify({
        "total_products": total
    })
@app.route("/api/total-sales")
def total_sales_api():

    total = get_total_sales()

    return jsonify({
        "total_sales": total
    })
@app.route("/api/total-udhaar")
def total_udhaar_api():

    total = get_total_udhaar()

    return jsonify({
        "total_udhaar": total
    })
@app.route("/api/search-product")
def search_product_api():

    name = request.args.get("name", "").strip().lower()

    products = get_products()

    for product in products:
        if name in product["name"].lower():

            return jsonify({
                "found": True,
                "name": product["name"],
                "price": product["price"],
                "quantity": product["quantity"]
            })

    return jsonify({
        "found": False,
        "message": "Product nahi mila"
    })

@app.route("/")
def home():
    products = get_products()
    total_products = get_total_products()
    total_sales = get_total_sales()
    sales = get_sales()
    customers = get_customers()
    total_udhaar = get_total_udhaar()

    return render_template(
        "index.html",
        products=products,
        total_products=total_products,
        total_sales=total_sales,
        sales=sales,
        customers=customers,
        total_udhaar=total_udhaar
    )

@app.route("/add-product", methods=["POST"])
def add_product_route():

    name = request.form.get("name")
    price = request.form.get("price")
    quantity = request.form.get("quantity")

    if not name or not price or not quantity:
        return "Please fill all fields!", 400

    add_product(name, float(price), int(quantity))

    return redirect(url_for("home"))

@app.route("/api/add-product", methods=["POST"])
def add_product_api():
    data = request.get_json()

    name = data.get("name")
    price = data.get("price")
    quantity = data.get("quantity")

    if not name or price is None or quantity is None:
        return jsonify({
            "success": False,
            "message": "Product details missing"
        })

    add_product(name, float(price), int(quantity))

    return jsonify({
        "success": True,
        "message": "Product successfully added"
    })


@app.route("/delete-product/<int:product_id>")
def delete_product_route(product_id):

    delete_product(product_id)

    return redirect(url_for("home"))

@app.route("/edit-product/<int:product_id>", methods=["GET", "POST"])
def edit_product_route(product_id):

    if request.method == "POST":

        name = request.form.get("name")
        price = request.form.get("price")
        quantity = request.form.get("quantity")

        update_product(product_id, name, float(price), int(quantity))

        return redirect(url_for("home"))

    product = get_product_by_id(product_id)

    return render_template("edit_product.html", product=product)

@app.route("/add-sale", methods=["POST"])
def add_sale_route():

    amount = request.form.get("amount")

    if not amount:
        return "Please enter sale amount!", 400

    add_sale(float(amount))

    return redirect(url_for("home"))

@app.route("/add-customer", methods=["POST"])
def add_customer_route():
    name = request.form.get("name")

    if not name:
        return "Please enter customer name!", 400

    add_customer(name)

    return redirect(url_for("home"))

@app.route("/add-udhaar", methods=["POST"])
def add_udhaar_route():
    customer_id = request.form.get("customer_id")
    amount = request.form.get("amount")

    if not customer_id or not amount:
        return jsonify({
            "success": False,
            "message": "Please fill all fields!"
        }), 400

    customer_id = int(customer_id)
    amount = float(amount)

    add_udhaar(customer_id, amount)

    customers = get_customers()

    customer = next(
        (c for c in customers if c["id"] == customer_id),
        None
    )

    return jsonify({
        "success": True,
        "customer_id": customer_id,
        "customer_udhaar": customer["udhaar"],
        "total_udhaar": get_total_udhaar(),
        "message": "Udhaar added successfully!"
    })

@app.route("/pay-udhaar", methods=["POST"])
def pay_udhaar_route():
    customer_id = request.form.get("customer_id")
    amount = request.form.get("amount")

    if not customer_id or not amount:
        return jsonify({
            "success": False,
            "message": "Please fill all fields!"
        }), 400

    customer_id = int(customer_id)
    amount = float(amount)

    updated = pay_udhaar(customer_id, amount)

    if updated == 0:
        return jsonify({
            "success": False,
            "message": "Invalid customer or payment exceeds pending udhaar!"
        }), 400

    customers = get_customers()

    customer = next(
        (c for c in customers if c["id"] == customer_id),
        None
    )

    return jsonify({
        "success": True,
        "customer_id": customer_id,
        "customer_udhaar": customer["udhaar"],
        "total_udhaar": get_total_udhaar(),
        "message": "Payment received successfully!"
    })
if __name__ == "__main__":
    create_tables()
    app.run(host="0.0.0.0", port=5000, debug=True)