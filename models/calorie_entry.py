from database.db import db
from datetime import datetime


class CalorieEntry(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("user.id"),
        nullable=False
    )

    food_id = db.Column(
        db.Integer,
        db.ForeignKey("food.id"),
        nullable=False
    )

    meal_type = db.Column(
        db.String(20),
        nullable=False
    )

    quantity = db.Column(
        db.Float,
        nullable=False
    )

    calories_consumed = db.Column(
        db.Float,
        nullable=False
    )

    protein_consumed = db.Column(
        db.Float,
        nullable=False
    )

    carbs_consumed = db.Column(
        db.Float,
        nullable=False
    )

    fat_consumed = db.Column(
        db.Float,
        nullable=False
    )

    date = db.Column(
        db.Date,
        nullable=False
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )


    user = db.relationship(
        "User",
        back_populates="calorie_entries"
    )


    food = db.relationship(
        "Food",
        back_populates="calorie_entries"
    )
