from datetime import date

from flask_sqlalchemy import SQLAlchemy


db = SQLAlchemy()


class Coupon(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    store = db.Column(db.String(120), nullable=False)
    code = db.Column(db.String(120), nullable=False)
    description = db.Column(db.String(300), nullable=True)
    discount_value = db.Column(db.Float, nullable=True)
    expiry_date = db.Column(db.Date, nullable=False)
    created_at = db.Column(db.Date, nullable=False, default=date.today)

    @property
    def status(self) -> str:
        today = date.today()
        if self.expiry_date < today:
            return "Expired"
        if (self.expiry_date - today).days <= 7:
            return "Expiring Soon"
        return "Active"
