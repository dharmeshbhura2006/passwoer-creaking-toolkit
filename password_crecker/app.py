from pathlib import Path
from flask import Flask, redirect, render_template, request, send_from_directory, session, url_for

from modules.audit import analyze_uploaded_csv
from modules.dictionary_generator import generate_candidates
from modules.hash_demo import hash_password
from modules.hash_identifier import identify_hash
from modules.report import build_report
from modules.strength_checker import analyze_password

app = Flask(__name__)
app.secret_key = "password-security-demo"

BASE_DIR = Path(__file__).resolve().parent
REPORTS_DIR = BASE_DIR / "reports"
REPORTS_DIR.mkdir(exist_ok=True)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/dictionary", methods=["GET", "POST"])
def dictionary():
    candidates = []
    status = "Ready"
    download_path = None

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        birth_year = request.form.get("birth_year", "").strip()
        nickname = request.form.get("nickname", "").strip()
        favorite_number = request.form.get("favorite_number", "").strip()

        if name:
            candidates = generate_candidates(
                name=name,
                birth_year=int(birth_year) if birth_year.isdigit() else None,
                nickname=nickname or None,
                favorite_number=int(favorite_number) if favorite_number.isdigit() else None,
            )
            output_path = REPORTS_DIR / "generated_dictionary.txt"
            output_path.write_text("\n".join(candidates), encoding="utf-8")
            download_path = output_path.name
            status = "Dictionary generated"
        else:
            status = "Please provide a name"

    return render_template(
        "dictionary.html",
        candidates=candidates,
        status=status,
        download_path=download_path,
    )


@app.route("/download-dictionary")
def download_dictionary():
    return send_from_directory(REPORTS_DIR, "generated_dictionary.txt", as_attachment=True)


@app.route("/hash-demo", methods=["GET", "POST"])
def hash_demo():
    result = None
    status = "Ready"

    if request.method == "POST":
        password = request.form.get("password", "").strip()
        if password:
            result = hash_password(password)
            status = "Hashes generated"
        else:
            status = "Please enter a password"

    return render_template("hash_demo.html", result=result, status=status)


@app.route("/hash-identifier", methods=["GET", "POST"])
def hash_identifier():
    result = None
    status = "Ready"

    if request.method == "POST":
        candidate = request.form.get("hash_value", "").strip()
        if candidate:
            result = identify_hash(candidate)
            status = "Hash analyzed"
        else:
            status = "Please enter a hash"

    return render_template("hash_identifier.html", result=result, status=status)


@app.route("/strength", methods=["GET", "POST"])
def strength():
    result = None
    status = "Ready"

    if request.method == "POST":
        password = request.form.get("password", "").strip()
        if password:
            result = analyze_password(password)
            status = "Strength analysis completed"
        else:
            status = "Please enter a password"

    return render_template("strength.html", result=result, status=status)


@app.route("/audit", methods=["GET", "POST"])
def audit():
    results = []
    status = "Ready"

    if request.method == "POST":
        uploaded_file = request.files.get("csv_file")
        if uploaded_file and uploaded_file.filename:
            results = analyze_uploaded_csv(uploaded_file)
            status = "Audit completed"
        else:
            results = analyze_uploaded_csv(None)
            status = "Loaded sample audit data"

        session["audit_results"] = results

    return render_template("audit.html", results=results, status=status)


@app.route("/report")
def report():
    results = session.get("audit_results", [])
    if not results:
        results = analyze_uploaded_csv(None)
        session["audit_results"] = results

    report_data = build_report(results)
    return render_template("report.html", report=report_data)


@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
