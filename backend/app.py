from flask import Flask,request,jsonify
import pandas as pd
from sklearn.cluster import KMeans
import joblib

app=Flask(__name__)

df = pd.DataFrame([
    ["sunil", 25.0, 1200, 3],
    ["vamsi", 18, 1300, 4],
    ["Ravi", 15.0, 1100, 2],
    ["Sneha", 12.0, 950, 1],
    ["Amit", 10.0, 850, 3],
    ["Priya", 8.0, 780, 2],
    ["Karan", 7.0, 650, 1],
    ["Meena", 5.0, 500, 2]
], columns=["name", "order_per", "highest_order", "couple_orders"])
x=df[["order_per","highest_order","couple_orders"]]
model=KMeans(n_clusters=2)
joblib.dump(model,"model.pkl")
@app.route('/predct',methods=["GET"])
def predict():
    model=joblib.load("model.pkl")
    df["cluster"]=model.fit_predict(x)
    loyal=df[df["cluster"]==1]
    occational=df[df["cluster"]==0]
    # loyal.to_csv("loyal.csv")
    # occational.to_csv("occational.csv")
    counts=df["cluster"].value_counts()
    loyal_customers=loyal.to_dict(orient="records")
    occational_customers=occational.to_dict(orient="records")
    occational_customers=occational.to_dict(orient="records")

    return jsonify({"message":"Welcome to KFC Customer Classification API","counts":list(counts),"lables":["loyal","occational"],"loyal_customers":loyal_customers,"occational_customers":occational_customers})

app.run(debug=True,host="localhost")
