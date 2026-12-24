from flask import *
import pandas as pd
from pathlib import Path
import sqlite3
import csv
from flask_sqlalchemy import SQLAlchemy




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

app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite3://queue.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False


### Database ###
db = SQLAlchemy(queue)

class Queue(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    priority = db.Column(db.String(10), nullable=True)
    description = db.Column(db.String(160), nullable=False)
    area = db.Column(db.String, defailt=False, nullable=False)
    created_at = db.Columb(db.DateTime, default=datetime.now(UTC+10), nullable=False)
    assignee = db.Column(db.String(15), nullable=True)
    status = db.Column(db.String(15), nullable=False)



### Old SQLITE DATABASE ###
{{{
# : If db not exist, then:
# queue_db = "queue.db"
# with sqlite3.connect(queue_db) as connection:
#     cursor = connection.cursor()
#     cursor.execute("""
#         CREATE TABLE IF NOT EXISTS queue (
#             Description text NOT NULL,
#             Area text,
#             Assignee text, 
#             Opened DATE,  
#             Priority INTEGER 
#         );""")
# with open(joblist_path, "r") as f:
#     csv_r = csv.reader(f)
#     next(csv_r)
# 
#     for row in csv_r:
#         cursor.execute(
#             """INSERT INTO queue (
#             Description, 
#             Area, 
#             Assignee, 
#             Opened, 
#             Priority) 
#             VALUES (?, ?, ?, ?, ?)""",
#             row[:5],
#         )
#     connection.commit()
#     connection.close()
#     print("Success")
}}}

### FRONTEND WEBPAGE ###

### WebPage Reads from CSV to display data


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


@queue.route("/")
    def ticketing_system():
        cur = get_db().cursor()
        

            return render_template("queue.html", total=len(df))
