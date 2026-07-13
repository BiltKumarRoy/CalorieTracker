from database.db import db
from datetime import datetime


class WeightEntry(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )


    user_id = db.Column(
        db.Integer,
        db.ForeignKey("user.id"),
        nullable=False
    )


    weight = db.Column(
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