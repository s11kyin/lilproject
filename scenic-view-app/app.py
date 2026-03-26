from flask import Flask, render_template, request, redirect, session, url_for
import random

app = Flask(__name__)
app.secret_key = "docker-learning-secret-key"

# Free scenic images from picsum.photos (no API key needed)
def get_scenic_images(count):
    """Generate random scenic image URLs"""
    images = []
    for i in range(count):
        # Each image gets a unique seed for variety
        seed = random.randint(1, 1000)
        images.append({
            "id": i + 1,
            "url": f"https://picsum.photos/seed/{seed}/400/300",
            "name": f"Scenic View #{i + 1}"
        })
    return images

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        pic_count = request.form.get("pic_count", 5)
        
        if username:
            session["username"] = username
            session["pic_count"] = int(pic_count)
            session["votes"] = {}
            return redirect(url_for("gallery"))
    
    return render_template("login.html")

@app.route("/gallery", methods=["GET", "POST"])
def gallery():
    if "username" not in session:
        return redirect(url_for("login"))
    
    if request.method == "POST":
        # Save vote for an image
        image_id = request.form.get("image_id")
        vote = request.form.get("vote")
        if image_id and vote:
            session["votes"][image_id] = vote
            session.modified = True
    
    # Generate images (use session to keep same images)
    if "images" not in session:
        session["images"] = get_scenic_images(session.get("pic_count", 5))
    
    return render_template(
        "gallery.html",
        username=session["username"],
        images=session["images"],
        votes=session.get("votes", {})
    )

@app.route("/results")
def results():
    if "username" not in session:
        return redirect(url_for("login"))
    
    votes = session.get("votes", {})
    likes = sum(1 for v in votes.values() if v == "like")
    dislikes = sum(1 for v in votes.values() if v == "dislike")
    
    return render_template(
        "results.html",
        username=session["username"],
        votes=votes,
        likes=likes,
        dislikes=dislikes,
        total=len(votes)
    )

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

if __name__ == "__main__":
    # host="0.0.0.0" is important for Docker!
    app.run(host="0.0.0.0", port=5000, debug=True)
