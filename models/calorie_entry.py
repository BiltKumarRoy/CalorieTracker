from database.db import db
from datetime import datetime


class CalorieEntry(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(db.Integer, nullable=False)

    food_id = db.Column(db.Integer, nullable=False)

    quantity = db.Column(db.Float, nullable=False)

    date = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )