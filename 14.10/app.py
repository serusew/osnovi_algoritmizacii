from flask import Flask, abort, render_template

app = Flask(__name__)
books = [
    {"title": "Маленький принц", "info": "Антуан де Сент-Экзюпери. Сказка о дружбе и путешествиях."},
    {"title": "Хоббит", "info": "Джон Толкин. Путешествие Бильбо вместе с гномами."},
]


@app.get("/")
def index():
    return render_template("index.html", books=books)


@app.get("/book/<int:number>/")
def detail(number):
    if number < 1 or number > len(books):
        abort(404)
    return render_template("book.html", book=books[number - 1])


if __name__ == "__main__":
    app.run()
