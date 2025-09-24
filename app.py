from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///todo.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class Todo(db.Model):
    sr = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    desc = db.Column(db.String(500))
    date_created = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<Todo {self.sr} - {self.title}>"


#  Main page (Home)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == 'POST':
        title = request.form.get('title')
        desc = request.form.get('desc')
        todo = Todo(title=title, desc=desc)
        db.session.add(todo)
        db.session.commit()
    
    alltodos = Todo.query.all()
    return render_template("index.html", alltodos=alltodos)

# delete a todo task

@app.route("/delete/<int:sr>")
def delete(sr):
    delete_todo = Todo.query.filter_by(sr=sr).first()
    db.session.delete(delete_todo)
    db.session.commit()
    return redirect("/")

# update a todo task

@app.route("/update/<int:sr>", methods=["GET", "POST"])
def update(sr):
    if request.method == 'POST':
        title = request.form.get('title')
        desc = request.form.get('desc')
        todo = Todo.query.filter_by(sr=sr).first()
        todo.title = title
        todo.desc = desc
        db.session.add(todo)
        db.session.commit()
        return redirect("/")
    todo = Todo.query.filter_by(sr=sr).first()
    return render_template("update.html", todo=todo)

if __name__ == "__main__":   
    app.run(debug=True)