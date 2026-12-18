from flask import *
import pandas as pd
from pathlib import Path
import sqlite3
import csv

# Python Webserver
queue = Flask(__name__)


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


### SQLITE DATABASE ###

queue_db = "queue.db"
with sqlite3.connect(queue_db) as connection:
    cursor = connection.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS queue (
            Description text NOT NULL,
            Area text,
            Assignee text, 
            Opened DATE,  
            Priority INTEGER 
        );""")
with open(joblist_path, "r") as f:
    csv_r = csv.reader(f)
    next(csv_r)

    for row in csv_r:
        cursor.execute(
            """INSERT INTO queue (
            Description, 
            Area, 
            Assignee, 
            Opened, 
            Priority) 
            VALUES (?, ?, ?, ?, ?)""",
            row[:5],
        )
    connection.commit()
    connection.close()
    print("Success")

### FRONTEND WEBPAGE ###

### WebPage Reads from CSV to display data:w


def get_db():
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(queue_db)
    return db

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

# I think I need a GET request, maybe POST for data flowing back via the webpage

@queue.route("/")
    def ticketing_system():
        cur = get_db().cursor()
        

            return render_template("queue.html", total=len(df))
