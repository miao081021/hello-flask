from flask import Flask,render_template,request,redirect
from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
import os
ADMIN_KEY = os.environ.get("ADMIN_KEY","本地测试用")

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///message.db"
db = SQLAlchemy(app)

class Message(db.Model):
    id = db.Column(db.Integer,primary_key=True)
    content = db.Column(db.String(200))
    time = db.Column(db.DateTime)
    name = db.Column(db.String(50))

with app.app_context():
    db.create_all()

print("数据库建好了!")

@app.route("/")
def board():
    messages = Message.query.all()
    return render_template("board.html",messages=messages)

@app.route("/add",methods=["POST"])
def add():
    content = request.form.get("content")
    name = request.form.get("name")
    msg = Message(content=content,time=datetime.now(),name=name)
    db.session.add(msg)
    db.session.commit()
    return redirect("/")

@app.route("/delete/<int:id>",methods = ["POST"])
def delete(id):
    key = request.form.get("key")
    if key != ADMIN_KEY:
        return "无权限",403
    msg = db.session.get(Message, id)
    if msg is None:
        return "留言不存在",404
    db.session.delete(msg)
    db.session.commit()
    return redirect("/")



if __name__ == "__main__":
    app.run(debug=True,port=5002)