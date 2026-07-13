from database.db import db
from datetime import datetime

from flask_login import UserMixin


class User(db.Model, UserMixin):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    username = db.Column(
        db.String(100),
        unique=True,
        nullable=False
    )

    email = db.Column(
        db.String(120),
        unique=True,
        nullable=False
    )

    password_hash = db.Column(
        db.String(200),
        nullable=False
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    
    profile = db.relationship(
    "UserProfile",
        backref="user",
        uselist=False,
        cascade="all, delete"
    )


    weight_entries = db.relationship(
    "WeightEntry",
        backref="user",
        lazy=True,
        cascade="all, delete"
    )


    calorie_entries = db.relationship(
        "CalorieEntry",
        back_populates="user",
        lazy=True
    )
