from datetime import date, datetime
import csv
import io

from flask import Flask, flash, redirect, render_template, request, send_file, url_for

from models import Coupon, db


app = Flask(__name__)
app.config["SECRET_KEY"] = "dev-secret-change-me"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///coupons.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)


with app.app_context():
    db.create_all()


@app.get("/")
def index():
    q = request.args.get("q", "").strip()
    status = request.args.get("status", "All")

    query = Coupon.query

    if q:
        like = f"%{q}%"
        query = query.filter((Coupon.store.ilike(like)) | (Coupon.code.ilike(like)) | (Coupon.description.ilike(like)))

    coupons = query.order_by(Coupon.expiry_date.asc()).all()

    if status != "All":
        coupons = [c for c in coupons if c.status == status]

    return render_template("index.html", coupons=coupons, q=q, status=status, today=date.today())


@app.post("/add")
def add_coupon():
    try:
        coupon = Coupon(
            store=request.form["store"].strip(),
            code=request.form["code"].strip(),
            description=request.form.get("description", "").strip(),
            discount_value=float(request.form["discount_value"]) if request.form.get("discount_value") else None,
            expiry_date=datetime.strptime(request.form["expiry_date"], "%Y-%m-%d").date(),
        )
        db.session.add(coupon)
        db.session.commit()
        flash("Coupon added.", "success")
    except Exception as exc:
        flash(f"Failed to add coupon: {exc}", "danger")
    return redirect(url_for("index"))


@app.post("/delete/<int:coupon_id>")
def delete_coupon(coupon_id: int):
    coupon = Coupon.query.get_or_404(coupon_id)
    db.session.delete(coupon)
    db.session.commit()
    flash("Coupon deleted.", "info")
    return redirect(url_for("index"))


@app.get("/export.csv")
def export_csv():
    coupons = Coupon.query.order_by(Coupon.expiry_date.asc()).all()
    stream = io.StringIO()
    writer = csv.writer(stream)
    writer.writerow(["store", "code", "description", "discount_value", "expiry_date", "status"])
    for c in coupons:
        writer.writerow([c.store, c.code, c.description, c.discount_value, c.expiry_date.isoformat(), c.status])

    memory = io.BytesIO()
    memory.write(stream.getvalue().encode("utf-8"))
    memory.seek(0)
    return send_file(memory, mimetype="text/csv", as_attachment=True, download_name="coupons.csv")


if __name__ == "__main__":
    app.run(debug=True)
