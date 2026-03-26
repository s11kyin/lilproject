"""
Enhanced version of app.py that uses Redis for persistent storage.
This demonstrates how containers communicate in Docker Compose.
"""
from flask import Flask, render_template, request, redirect, session, url_for
import redis
import json
import os
import random

app = Flask(__name__)
app.secret_key = "docker-learning-secret-key"

# Connect to Redis
# "redis" is the SERVICE NAME from docker-compose.yml
# Docker Compose creates a network where services can find each other by name!
redis_host = os.environ.get("REDIS_HOST", "redis")
redis_client = redis.Redis(host=redis_host, port=6379, decode_responses=True)

def get_scenic_images(count):
    """Generate random scenic image URLs"""
    images = []
    for i in range(count):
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
            
            # Generate and store images in Redis
            images = get_scenic_images(int(pic_count))
            redis_client.set(f"user:{username}:images", json.dumps(images))
            redis_client.delete(f"user:{username}:votes")
            
            return redirect(url_for("gallery"))
    
    return render_template("login.html")

@app.route("/gallery", methods=["GET", "POST"])
def gallery():
    if "username" not in session:
        return redirect(url_for("login"))
    
    username = session["username"]
    
    if request.method == "POST":
        image_id = request.form.get("image_id")
        vote = request.form.get("vote")
        if image_id and vote:
            # Store vote in Redis
            redis_client.hset(f"user:{username}:votes", image_id, vote)
    
    # Get images and votes from Redis
    images_json = redis_client.get(f"user:{username}:images")
    images = json.loads(images_json) if images_json else []
    votes = redis_client.hgetall(f"user:{username}:votes")
    
    return render_template(
        "gallery.html",
        username=username,
        images=images,
        votes=votes
    )

@app.route("/results")
def results():
    if "username" not in session:
        return redirect(url_for("login"))
    
    username = session["username"]
    votes = redis_client.hgetall(f"user:{username}:votes")
    
    likes = sum(1 for v in votes.values() if v == "like")
    dislikes = sum(1 for v in votes.values() if v == "dislike")
    
    return render_template(
        "results.html",
        username=username,
        votes=votes,
        likes=likes,
        dislikes=dislikes,
        total=len(votes)
    )

@app.route("/stats")
def stats():
    """Show global stats from Redis - demonstrates data persistence!"""
    all_keys = redis_client.keys("user:*:votes")
    total_users = len(set(k.split(":")[1] for k in all_keys))
    
    total_likes = 0
    total_dislikes = 0
    for key in all_keys:
        votes = redis_client.hgetall(key)
        total_likes += sum(1 for v in votes.values() if v == "like")
        total_dislikes += sum(1 for v in votes.values() if v == "dislike")
    
    return f"""
    <h1>Global Stats (from Redis)</h1>
    <p>Total users: {total_users}</p>
    <p>Total likes: {total_likes}</p>
    <p>Total dislikes: {total_dislikes}</p>
    <p><a href="/">Back to app</a></p>
    """

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
