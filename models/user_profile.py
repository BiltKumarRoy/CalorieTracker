from database.db import db
from datetime import datetime


class UserProfile(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )


    user_id = db.Column(
        db.Integer,
        db.ForeignKey("user.id"),
        nullable=False,
        unique=True
    )


    age = db.Column(
        db.Integer,
        nullable=False
    )


    height = db.Column(
        db.Float,
        nullable=False
    )


    activity_level = db.Column(
        db.String(50),
        nullable=False
    )


    goal_type = db.Column(
        db.String(50),
        nullable=False
    )


    goal_weight = db.Column(
        db.Float,
        nullable=False
    )


    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )