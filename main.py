from flask import Flask
from functools import wraps

def h1(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        return f"<h1>{func(*args, **kwargs)}</h1>"
    return wrapper

def modify(color="black", alignment="center"):
    def decorator(func):
        @wraps(func)
        def wrap(*args,**kwargs):
            result = func(*args,**kwargs)
            return f"<div style = text-align:{alignment};color:{color};padding:20px;>{result}</div> "
        return wrap
    return decorator

app = Flask(__name__)

@app.route("/")
@h1
@modify(color="green")
def home():
    return ("Guess a number between 0 and 9 </br>"
            "<img src='https://media.giphy.com/media/3o7aCSPqXE5C6T8tBC/giphy.gif'/>")


@app.route("/<int:number>")
@h1
def num(number):

    if  4 > number > -1 :
        return modify(color="red")(lambda: "Too Low, Try again!<br/><img src='https://media.giphy.com/media/jD4DwBtqPXRXa/giphy.gif'/>")()
    elif 4 < number < 10:
        return modify(color="purple")(lambda: "Too High, Try again!<br/><img src='https://media.giphy.com/media/jD4DwBtqPXRXa/giphy.gif'/>")()
    elif number == 4:
        return modify(color="blue")(lambda: "Congrats, You've got it!<br/><img src='https://media.giphy.com/media/4T7e4DmcrP9du/giphy.gif'/>")()
    return None


if __name__== "__main__":
    app.run(debug=True)