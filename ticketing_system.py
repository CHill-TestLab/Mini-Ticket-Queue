from pathlib import Path

import pandas as pd
from flask import Flask, flash, redirect, render_template, request, url_for
from flask_sqlalchemy import SQLAlchemy, func

### CREATION/VALIDATION OF CSV ###

# Create CSV from todo.txt
todo = Path("~/.todo/todo.txt").expanduser()
completed = Path("~/.todo/done.txt")
joblist_path = Path("job_list.csv")
headers = ["Description", "Area", "Assignee", "Opened", "Priority"]

# IF CSV does not exist, then Create, else append to CSV
if not joblist_path.is_file():
    pd.DataFrame(columns=headers)
    df = pd.read_csv(todo, sep=r"[+@]", engine="python", header=None, names=headers)
    df.to_csv(
        "job_list.csv",
        index=False,
    )

else:
    df1 = pd.read_csv(todo, sep=r"[+@]", engine="python", header=None, names=headers)
    df2 = pd.read_csv(joblist_path)
    if not df1.equals(df2):
        # TODO: compare differences and append to csv
        # df1.compare(df2)
        # overwrite job_list [Temporary]
        df1.to_csv(joblist_path, index=False)


### Python Webserver ###
queue = Flask(__name__)

queue.config["SQLALCHEMY_DATABASE_URI"] = "sqlite3://queue.db"
queue.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False


### Database ###
db = SQLAlchemy(queue)


class Queue(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    priority = db.Column(db.String(10), nullable=True)
    description = db.Column(db.String(160), nullable=False)
    area = db.Column(db.String, defailt=False, nullable=False)
    created_at = db.Column(
        db.DateTime(timezone=True), server_default=func.now(), nullable=False
    )
    assignee = db.Column(db.String(15), nullable=True)
    status = db.Column(db.String(15), nullable=False)


@queue.get("/")
def home():
    return render_template("index.html")


@queue.post("/add")
def add():
    description = request.form.get("description", "").strip()
    if not description:
        flash("Enter description here: ")
        return redirect(url_for("home"))
    db.session.add(queue(title=description))
    db.session.commit()
    flash("Task added")
