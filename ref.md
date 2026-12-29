# Ticketing System References

## Pandas

### if csv exists, append to data
https://stackoverflow.com/questions/17530542/how-to-add-pandas-data-to-an-existing-csv-file

### if file exists check
https://docs.python.org/3/library/pathlib.html#pathlib.Path.exists
https://stackoverflow.com/questions/82831/how-do-i-check-whether-a-file-exists-without-exceptions

### compare dataframes
https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.compare.html
https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.equals.html#pandas.DataFrame.equals


### series vs dataframe
https://www.geeksforgeeks.org/pandas/dataframe-vs-series-in-pandas/

## Flask

### SQLite3 with Flask
https://flask.palletsprojects.com/en/stable/patterns/sqlite3/
##### I swapped out panda dataframes for a SQLite database

### HTTP Request Methods
https://www.w3schools.com/tags/ref_httpmethods.asp

## sqlite3


### creating tables
https://www.sqlitetutorial.net/sqlite-python/creating-tables/
https://adamtlee.medium.com/data-creating-a-database-with-sqlite3-and-python-82c200a14b6b

### importing CSV 
https://www.freecodecamp.org/news/work-with-sqlite-in-python-handbook/#heading-how-to-export-and-import-data-bonus-section /// This one wasn't very clear 
https://tongere.hashnode.dev/python-sqlite3-with-csv-and-pandas

### Tuples
https://www.w3schools.com/python/python_tuples.asp

##### within a looped cursor.execute() I didn't specify each row as a TUPLE

### SQLAlchemy
https://youtube.com/playlist?list=PLMLdiraLeES2VyXBZusCdkcvDByKStS_-&si=MfdgiWhgLZZc83zT

##### I was having trouble figuring out how to display sqlite3 in html simply
##### This video series showed me SQLAlchemy, and reintroduced jinja
##### I created a new branch on git to save my old work, then refactored the database schema

https://flask-sqlalchemy.readthedocs.io/en/stable/quickstart/

##### the video only took me so far, transitioned to docs to get db working
