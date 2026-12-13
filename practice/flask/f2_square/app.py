"""
🟡 MEDIUM · Exercise F2: Square of a number
Task: visiting /square/7 shows "7 × 7 = 49". Any number should work: /square/12 shows 144.

There is NO solution for this one: you write it. The starter code below already runs:
the home page works, but its link gives "404 Not Found" until you finish TODO 1 and 2.

Run it (terminal in the practice/flask/f2_square folder):
    python app.py
Then open http://127.0.0.1:8000 . Save the file and refresh the browser after each TODO.

Stuck? Ask your AI tutor: "I'm on TODO 1 of practice F2. Give me one hint, not the answer."
"""
from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return "<h1>Home</h1><a href='/square/7'>Square of 7</a> | <a href='/cube/3'>Cube of 3</a>"


# TODO 1 & TODO 2: route for /square/<int:n> and square(n) function
@app.route("/square/<int:n>")
def square(n):
    result = n * n
    # TODO 3: link back to home page
    return f"<h1>{n} × {n} = {result}</h1><a href='/'>Home</a>"


# TODO 4 (extra): add /cube/<int:n> that shows n × n × n.
@app.route("/cube/<int:n>")
def cube(n):
    result = n * n * n
    return f"<h1>{n} × {n} × {n} = {result}</h1><a href='/'>Home</a>"


if __name__ == "__main__":
    app.run(debug=True, port=8000)
