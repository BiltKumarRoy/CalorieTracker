from database.db import db


class Food(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100), nullable=False)

    calories = db.Column(db.Integer, nullable=False)

    category = db.Column(db.String(50), nullable=False)


    user_id = db.Column(
        db.Integer,
        db.ForeignKey("user.id"),
        nullable=False
    )