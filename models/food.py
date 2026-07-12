from database.db import db
from datetime import datetime


class Food(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    name = db.Column(
        db.String(100),
        nullable=False
    )

    category = db.Column(
        db.String(50),
        nullable=False
    )

    serving_size = db.Column(
        db.String(50),
        nullable=False
    )


    calories = db.Column(
        db.Integer,
        nullable=False
    )

    protein = db.Column(
        db.Float,
        nullable=False
    )

    carbs = db.Column(
        db.Float,
        nullable=False
    )

    fat = db.Column(
        db.Float,
        nullable=False
    )


    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )


    calorie_entries = db.relationship(
        "CalorieEntry",
        back_populates="food",
        lazy=True
    )


