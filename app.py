import os
from flask import Flask, request, render_template
import acoustid

API_KEY = "75OTsis2aY"
UPLOAD_FOLDER = "uploads"

app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# make sure uploads folder exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        file = request.files["audio"]
        file_path = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
        file.save(file_path)

        try:
            results = acoustid.match(API_KEY, file_path)
            for score, rid, title, artist in results:
                return render_template(
                    "result.html",
                    title=title,
                    artist=artist,
                    album="(lookup via MusicBrainz)",
                    artwork=f"https://coverartarchive.org/release/{rid}/front-250.jpg"
                )
        except Exception as e:
            return f"Error: {e}"

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
