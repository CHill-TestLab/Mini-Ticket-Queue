from pathlib import Path

import pandas as pd
from flask import Flask, flash, redirect, render_template, request, url_for
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import func
from sqlalchemy_utils import database_exists, create_database
from sqlalchemy.orm import DeclarativeBase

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

queue.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///queue.db"
queue.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(model_class=DeclarativeBase)

### Database ###


# Define Schema
class Queue(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    priority = db.Column(db.String(10), nullable=True)
    description = db.Column(db.String(160), nullable=False)
    area = db.Column(db.String, nullable=False)
    created_at = db.Column(
        db.DateTime(timezone=True), server_default=func.now(), nullable=False
    )
    assignee = db.Column(db.String(15), nullable=True)
    status = db.Column(db.String(15), nullable=False)


with queue.app_context():
    if not ("queue.db"):
        db.create_all()

with open(joblist_path, "r") as f:
    conn = queue.raw_connection()
    cursor = conn.cursor()
    cmd = "COPY joblist_path(col1, col2, col3, col4) FROM STDIN WITH (FORMAT CSV, HEADER TRUE)"
    cursor.copy_expert(cmd, f)
    conn.commit()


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


@queue.route("/")
def index():
    items = db.session.execute(db.select(Queue)).scalars().all()
    return render_template("index.html", items=items)
