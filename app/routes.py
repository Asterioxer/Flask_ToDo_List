from flask import Blueprint, render_template, request, redirect, url_for
from .models import Task
from . import db

main = Blueprint('main', __name__)

# Display tasks and create new task
@main.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        task_content = request.form['content']
        new_task = Task(content=task_content)
        try:
            db.session.add(new_task)
            db.session.commit()
            return redirect(url_for('main.index'))
        except:
            return "There was an issue adding your task"

    tasks = Task.query.order_by(Task.date_created.desc()).all()
    return render_template('index.html', tasks=tasks)

# Update task
@main.route('/update/<int:id>', methods=['GET', 'POST'])
def update(id):
    task = Task.query.get_or_404(id)
    if request.method == 'POST':
        task.content = request.form['content']
        try:
            db.session.commit()
            return redirect(url_for('main.index'))
        except:
            return "There was an issue updating your task"
    return render_template('update.html', task=task)

# Delete task
@main.route('/delete/<int:id>')
def delete(id):
    task = Task.query.get_or_404(id)
    try:
        db.session.delete(task)
        db.session.commit()
        return redirect(url_for('main.index'))
    except:
        return "There was a problem deleting that task"
