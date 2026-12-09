from flask import Flask, abort, render_template

app = Flask(__name__)
movies = [
    {"title": "Интерстеллар", "rating": 8.7, "info": "Фантастика о космической экспедиции."},
    {"title": "Рататуй", "rating": 8.1, "info": "История маленького повара в Париже."},
]


@app.get("/")
def index():
    return render_template("index.html", movies=movies)


@app.get("/movie/<int:number>/")
def detail(number):
    if number < 1 or number > len(movies):
        abort(404)
    return render_template("movie.html", movie=movies[number - 1])


if __name__ == "__main__":
    app.run()
