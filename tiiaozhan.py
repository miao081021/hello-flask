from flask import Flask,render_template,request

app = Flask(__name__)

@app.route("/")
def moren():
    return "<h1>这是一个默认页面嗯对</h1>"

@app.route("/user/<name>")
def index(name):
    return f"<h1>我是{name}呀</h1><p>这是一个新的页面</p>"

@app.route("/add/<a>/<b>")
def add(a,b):
    a = int(a)
    b = int(b)
    return f"{a}+{b}={a+b}"

@app.route("/form")
def form():
    return render_template("form.html")

@app.route("/greet",methods=["POST"])
def greet():
    username = request.form.get("username")
    return f"<h1>收到,{username}</h1>"


if __name__ == "__main__":
    app.run(debug=True,port=5001)
