from flask import Flask, render_template, session

app = Flask(__name__)
app.secret_key = "counter-local-demo"
app.config["SESSION_COOKIE_NAME"] = "visit_counter"


@app.get("/")
def index():
    session["visits"] = session.get("visits", 0) + 1
    return render_template("index.html", count=session["visits"])


@app.post("/reset")
def reset():
    session["visits"] = 0
    return render_template("index.html", count=0)


if __name__ == "__main__":
    app.run()
