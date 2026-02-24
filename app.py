from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

# ------------------- HOME -------------------
@app.route("/")
def home():
    return render_template("index.html")

# ------------------- SITE HEALTH -------------------
@app.route("/site-health", methods=["GET", "POST"])
def site_health():
    status = None
    site_id = None

    if request.method == "POST":
        site_id = request.form["site_id"]
        signal = int(request.form["signal"])

        if signal >= -70:
            status = "Excellent Signal ✅"
        elif -90 <= signal < -70:
            status = "Average Signal ⚠️"
        else:
            status = "Poor Signal ❌"

    return render_template("site_health.html", status=status, site_id=site_id)

# ------------------- EMF CHECKER -------------------
@app.route("/emf-checker", methods=["GET", "POST"])
def emf_checker():
    status = None
    emf_value = None
    limit = 0.45  # Safe limit in W/m²

    if request.method == "POST":
        emf_value = float(request.form["emf_value"])

        if emf_value <= limit:
            status = "Safe ✅"
        else:
            status = "Unsafe ⚠️"

    return render_template("emf_checker.html", status=status, emf_value=emf_value)

# ------------------- EXCEL AUTOMATION -------------------
@app.route("/excel-automation", methods=["GET", "POST"])
def excel_automation():
    table = None

    if request.method == "POST":
        file = request.files["excel_file"]

        if file:
            # Read Excel using Pandas
            df = pd.read_excel(file)

            # Example Processing: Copy first column as "Processed"
            df["Processed"] = df.iloc[:, 0]

            # Convert dataframe to HTML table for browser display
            table = df.to_html(classes="table table-bordered table-striped", index=False)

    return render_template("excel_automation.html", table=table)

# ------------------- RUN SERVER -------------------
if __name__ == "__main__":
    app.run(debug=True)
