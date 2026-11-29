"""第一个 Flask 应用：三条路由，感受一下 Web 后端在做什么"""
from flask import Flask,render_template

app = Flask(__name__)

@app.route("/")
def index():
    return "<h1>小鹿鹿我爱你呀</h1><p>这是服务器返回给浏览器的页面</p>"

@app.route("/user/<name>")
def user(name):
    return render_template("user.html",name=name)

@app.route("/api/time")
def time_api():
    from datetime import datetime
    return {"now": datetime.now().isoformat()}

@app.route("/about")
def about():
    return"<h1>我是小鹿鹿呀</h1><p>这是一个about界面</p>"

@app.route("/form")
def form():
    return render_template("form.html")
if __name__ == "__main__":
    app.run(debug=True)
