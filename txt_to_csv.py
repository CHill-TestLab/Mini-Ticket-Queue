from pathlib import Path
import pandas as pd


# ====== CREATION/VALIDATION OF CSV =======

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
