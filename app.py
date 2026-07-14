from flask import Flask, render_template, request
from ai_service import generate_visual

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/login")
def login():
    return render_template("login_page.html")

@app.route("/page2")
def page2():
    return render_template("2nd_page.html")

@app.route("/page3")
def page3():
    return render_template("3rd_page.html")
@app.route("/generate", methods=["POST"])
def generate():
    prompt = request.form.get("prompt")

    result = generate_visual(prompt)

    return render_template(
        "final_4_pages.html",
        result=result
    )

@app.route("/final")
def final():
    return render_template("final_4_pages.html")

import os

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000))
    )