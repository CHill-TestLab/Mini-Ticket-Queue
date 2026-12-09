from flask import *
import pandas as pd
from pathlib import Path


# Python Webserver
queue = Flask(__name__)

# Create CSV from todo.txt data
todo = Path("~/.todo/todo.txt").expanduser()
completed = Path("~/.todo/done.txt")
csv = Path("job_list.csv")

# check if todo exists, if not throw error

# read CSV
headers = ["Title", "Project", "Area"]
# IF CSV does not exist, then Create else append to CSV
if not csv.is_file():
    pd.DataFrame(columns=headers)
    df = pd.read_csv(todo, sep=r"[+@]", engine="python", header=None, names=headers)
    df.to_csv("job_list.csv", index=False)

if csv.is_file():
    # read txt
    df1 = pd.read_csv(todo, sep=r"[+@]", engine="python", header=None, names=headers)

    # read csv
    df2 = pd.read_csv("job_list.csv")

    # if not match contents of text file
    if not df1.equals(df2):
        # TODO: compare differences and append to csv
        # df1.compare(df2)
        #
        # overwrite job_list [Temporary]
        df1.to_csv("job_list.csv", index=False)

# convert csv to html
df = pd.read_csv("job_list.csv")
df.to_html("templates/job_list.html", columns=headers, index=False)


### WebPage Reads from CSV to display data
@queue.route("/")
def ticketing_system():
    df = pd.read_csv("job_list.csv").fillna("")
    for col in df.columns:
        df[col] = df[col].astype(str).str.strip()
        df["Area"] = df["Area"].replace("", "")
        groups = {area: g.to_dict("records") for area, g in df.groupby("Area")}
    return render_template("queue.html", groups=groups, total=len(df))
