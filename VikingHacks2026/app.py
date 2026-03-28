from flask import Flask, render_template, request
from ai import *
app = Flask(__name__)


@app.route('/')
def index():
    return render_template("landing.html")


@app.route("/upload", methods=["POST"])
def results1():
    file = request.files["file"]
    image_path = responseResumedoer(file)

    # ✅ Pass image path to HTML
    return render_template("results.html", image_path=image_path)

@app.route("/builder", methods=["POST"])
def results2():
    name = request.form.get("fullName")
    target = request.form.get("targetRole")
    email = request.form.get("email")
    xpLevel = request.form.get("experienceLevel")
    summery = request.form.get("summary")
    xpHighlits = request.form.get("highlights")
    skills = request.form.get("skills")
    projects = request.form.get("projects")
    putTogether = f"Name: {name} Target Job: {target} Email: {email} experience: {xpLevel} Summary: {summery} Highlights: {xpHighlits} Skills: {skills} projects: {projects}"

    image_path = resumeGenerator(putTogether)

    # ✅ Pass image path to HTML
    return render_template("results.html", image_path=image_path)


@app.route("/add", methods=["POST"])
def add():
    features = request.form.get("extraFeatures")
    name = addMore(features)
    return render_template("results.html")
if __name__ == '__main__':
    app.run()
