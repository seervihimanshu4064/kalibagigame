from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
db = SQLAlchemy()

class Player(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False, unique=True)
    entries = db.relationship('Entry', backref='player', cascade='all, delete-orphan')


class Entry(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    player_id = db.Column(db.Integer, db.ForeignKey('player.id'), nullable=False)
    prediction= db.Column(db.Integer, nullable=False) # declared bolya
    extra_value= db.Column(db.Float, nullable=True, default=0.0) # extra
    success = db.Column(db.Boolean, nullable=False, default=False) # special rule: if True, fayda ignored
    
