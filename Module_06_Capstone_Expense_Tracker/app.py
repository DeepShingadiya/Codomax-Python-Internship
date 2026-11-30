from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from pathlib import Path

app=Flask(__name__)
app.config["SECRET_KEY"]="demo-secret-change-before-deployment"
app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///expenses.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"]=False
db=SQLAlchemy(app)

class Expense(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    title=db.Column(db.String(120),nullable=False)
    category=db.Column(db.String(60),nullable=False)
    amount=db.Column(db.Float,nullable=False)
    expense_date=db.Column(db.Date,nullable=False)
    note=db.Column(db.String(300),default="")

@app.route("/")
def index():
    expenses=Expense.query.order_by(Expense.expense_date.desc(),Expense.id.desc()).all()
    total=sum(e.amount for e in expenses)
    categories={}
    for e in expenses: categories[e.category]=categories.get(e.category,0)+e.amount
    return render_template("index.html",expenses=expenses,total=total,categories=categories)

@app.route("/add",methods=["POST"])
def add():
    title=request.form.get("title","").strip()
    category=request.form.get("category","").strip()
    amount=request.form.get("amount","")
    date=request.form.get("expense_date","")
    note=request.form.get("note","").strip()
    try:
        value=float(amount)
        date_value=datetime.strptime(date,"%Y-%m-%d").date()
        if not title or not category or value<=0: raise ValueError
        db.session.add(Expense(title=title,category=category,amount=value,expense_date=date_value,note=note))
        db.session.commit(); flash("Expense added.")
    except (ValueError,TypeError):
        flash("Please enter valid details and an amount greater than zero.")
    return redirect(url_for("index"))

@app.route("/delete/<int:expense_id>",methods=["POST"])
def delete(expense_id):
    expense=db.session.get(Expense,expense_id)
    if not expense: flash("Expense not found.")
    else: db.session.delete(expense); db.session.commit(); flash("Expense deleted.")
    return redirect(url_for("index"))

with app.app_context(): db.create_all()
if __name__=="__main__": app.run(debug=True)
