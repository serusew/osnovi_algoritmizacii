from flask import Flask, abort, redirect, render_template, session

app = Flask(__name__)
app.secret_key = "shop-local-demo"
app.config["SESSION_COOKIE_NAME"] = "shop_cart"

products = {
    "pen": {"name": "Ручка", "price": 25, "category": "Канцтовары"},
    "notebook": {"name": "Тетрадь", "price": 60, "category": "Канцтовары"},
    "apple": {"name": "Яблоко", "price": 35, "category": "Фрукты"},
}


@app.get("/")
def index():
    return render_template("index.html", products=products)


@app.post("/add/<code>")
def add(code):
    if code not in products:
        abort(404)
    cart = session.get("cart", {})
    cart[code] = cart.get(code, 0) + 1
    session["cart"] = cart
    return redirect("/")


@app.get("/cart")
def cart():
    items = session.get("cart", {})
    total = sum(products[code]["price"] * count for code, count in items.items())
    return render_template("cart.html", items=items, products=products,
                           total=total, count=sum(items.values()))


@app.post("/remove/<code>")
def remove(code):
    items = session.get("cart", {})
    items.pop(code, None)
    session["cart"] = items
    return redirect("/cart")


@app.post("/clear")
def clear():
    session.pop("cart", None)
    return redirect("/cart")


if __name__ == "__main__":
    app.run()
