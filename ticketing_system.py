from flask import Flask, flash, redirect, render_template, request, url_for
from sqlalchemy import Column, Integer, String, create_engine, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy.sql import func

app = Flask(__name__)

# ========= SQLAlchemy =========

engine = create_engine("sqlite:///queue.db", echo=True)

Base = declarative_base()


# Define Schema
class Queue(Base):
    __tablename__ = "queue"
    id = Column(Integer, primary_key=True)
    priority = Column(String(10), nullable=False)
    description = Column(String(160), nullable=False)
    area = Column(String, nullable=False)
    # created_at = Column(
    #    DateTime(timezone=False), server_default=func.now(), nullable=True
    # )
    assignee = Column(String(15), nullable=False)
    status = Column(String(15), nullable=False)


Base.metadata.create_all(engine)
SessionLocal = sessionmaker(bind=engine)

with SessionLocal() as session:
    test_row = Queue(
        priority="High",
        description="Check database table rendering",
        area="Backend",
        assignee="Alex",
        status="Open",
    )
    session.add(test_row)
    session.commit()
# session = Session()

# display_table = session.query(Queue).all()

# session.commit()

# ======= Flask ========


@app.route("/", methods=["GET"])
def index():
    with SessionLocal() as session:
        display_table = session.query(Queue).all()

    return render_template("index.html", display_table=display_table)
