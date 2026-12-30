from flask import Flask, flash, redirect, render_template, request, url_for
from sqlalchemy import Column, Integer, String, create_engine, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy.sql import func

queue = Flask(__name__)

# ======= SQLAlchemy =======

engine = create_engine("sqlite:///queue.db", echo=True)

Base = declarative_base()


# Define Schema
class Queue(Base):
    __tablename__ = "queue"
    id = Column(Integer, primary_key=True)
    priority = Column(String(10), nullable=True)
    description = Column(String(160), nullable=False)
    area = Column(String, nullable=False)
    created_at = Column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )
    assignee = Column(String(15), nullable=True)
    status = Column(String(15), nullable=False)


Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()

session.commit()

# ======= Flask ========


@queue.get("/")
def home():

    return render_template("index.html")


@queue.post("/add")
def add():
    description = request.form.get("description", "").strip()
    if not description:
        flash("Enter description here: ")
        return redirect(url_for("home"))
    queue.session.add(queue(title=description))
    queue.session.commit()
    flash("Task added")


@queue.route("/")
def index():
    items = queue.session.execute(queue.select(Queue)).scalars().all()
    return render_template("index.html", items=items)
