from flask import Blueprint, render_template
import pandas as pd

time_bp = Blueprint("time_page", __name__)

@time_bp.route("/time_map")
def time_map_view():
    df = pd.read_csv("data/ocean_temp_anomaly_2000_onwards.csv", nrows=5000)
    df["time"] = pd.to_datetime(df["time"]).astype(str)
    points = df.to_dict(orient="records")
    return render_template("time_map.html", points=points)
