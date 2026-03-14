from flask import Flask, render_template, request
import pandas as pd
from model import detect_theft

app = Flask(__name__)

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/upload', methods=['POST'])
def upload():

    if 'file' not in request.files:
        return render_template("error.html",
                               message="No file uploaded!")

    file = request.files['file']

    if file.filename == "":
        return render_template("error.html",
                               message="No file selected!")

    if not file.filename.endswith(".csv"):
        return render_template("error.html",
                               message="Wrong file format! Please upload a CSV file.")

    data = pd.read_csv(file)

    result = detect_theft(data)

    table = result.to_html(classes="table table-striped")

    return render_template("result.html", table=table)


if __name__ == "__main__":
    app.run(debug=True)