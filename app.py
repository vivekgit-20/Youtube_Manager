from flask import Flask, render_template, request, redirect, url_for
import db_ops

app = Flask(__name__)

@app.route("/")
def index():
    videos = db_ops.list_videos()
    return render_template("index.html", videos=videos)

@app.route("/add", methods=["POST"])
def add_video():
    name = request.form["name"]
    time = request.form["time"]
    db_ops.add_video(name, time)
    return redirect(url_for("index"))

@app.route("/update/<video_id>", methods=["POST"])
def update_video(video_id):
    new_name = request.form["name"]
    new_time = request.form["time"]
    db_ops.update_video(video_id, new_name, new_time)
    return redirect(url_for("index"))

@app.route("/delete/<video_id>")
def delete_video(video_id):
    db_ops.delete_video(video_id)
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
