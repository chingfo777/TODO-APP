from flask import Flask, request, redirect, url_for, render_template
from flask_sqlalchemy import SQLAlchemy
app = Flask(__name__)

# SQLite Database Setup
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///todo.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)


# Task Model (Database Table)
class Task(db.Model):
    id= db.Column(db.Integer,primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    category = db.Column(db.String(50), default='General')
    is_completed = db.Column(db.Boolean,default = False)

# Create Database Table
with app.app_context():
    db.create_all()

# 1. READ: SHOW ALL TASKS ON HOME PAGE

@app.route('/')
def index():
    tasks = Task.query.all()
    return render_template('index.html',tasks=tasks)


# 2. CREATE: ADD NEW TASKS
@app.route('/add',methods=['POST'])
def add_task():
    title= request.form.get('title')
    category = request.form.get('category')
    if title:
        new_task=Task(title=title,category=category)
        db.session.add(new_task)
        db.session.commit()
    return redirect(url_for('index'))

# 3. UPDATE: change task status (complete / pending)
@app.route('/toggle/<int:task_id>')
def toggle_task(task_id):
    task=Task.query.get_or_404(task_id)
    task.is_completed = not task.is_completed
    db.session.commit()
    return redirect(url_for('index'))

# 4. DELETE: to delete task
@app.route('/delete/<int:task_id>')
def delete_task(task_id):
    task = Task.query.get_or_404(task_id)
    task.is_completed = not task.is_completed
    db.session.delete(task)
    db.session.commit()
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)