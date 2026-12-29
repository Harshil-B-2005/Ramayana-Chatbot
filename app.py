from pathlib import Path

from flask import Flask, abort, render_template

app = Flask(__name__)

# Character pages contain their own predefined questions and answers.
# No login, database, Firebase, API, session, or CORS integration is required.
TEMPLATE_DIR = Path(app.root_path) / "templates"
CHARACTERS = {
    path.stem for path in TEMPLATE_DIR.glob("*.html") if path.stem != "index"
}


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/<character>")
def character_page(character):
    if character not in CHARACTERS:
        abort(404)
    return render_template(f"{character}.html")


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
