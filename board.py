from flask import Flask,render_template,request,redirect
from datetime import datetime
from flask_sqlalchemy import SQLAlchemy


app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///message.db"
db = SQLAlchemy(app)

class Message(db.Model):
    id = db.Column(db.Integer,primary_key=True)
    content = db.Column(db.String(200))
    time = db.Column(db.DateTime)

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
    msg = Message(content=content,time=datetime.now())
    db.session.add(msg)
    db.session.commit()
    return redirect("/")

@app.route("/delete/<id>")
def delete(id):
    db.session.delete(Message.query.get(id))
    db.session.commit()
    return redirect("/")



if __name__ == "__main__":
    app.run(debug=True,port=5002)