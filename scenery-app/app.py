from flask import Flask, render_template_string, request, session, redirect, url_for
import random

app = Flask(__name__)
app.secret_key = 'docker_secret_key' # Needed for session tracking

# Simple CSS for a "Technical" look
BASE_HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Scenic Docker Pro</title>
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css">
    <style>
        body { background: #f8f9fa; padding: 50px; text-align: center; }
        .card { max-width: 600px; margin: auto; padding: 20px; border-radius: 15px; box-shadow: 0 4px 8px rgba(0,0,0,0.1); }
        .scenic-img { width: 100%; height: 300px; object-fit: cover; border-radius: 10px; margin-bottom: 15px; }
    </style>
</head>
<body>
    <div class="card">
        {{ content | safe }}
        <div class="mt-4">
            <a href="/reset" class="btn btn-outline-secondary btn-sm">Restart</a>
            <a href="/quit" class="btn btn-outline-danger btn-sm">Quit</a>
        </div>
    </div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    # START PAGE
    if 'username' not in session:
        return render_template_string(BASE_HTML, content="""
            <h1>Scenic Explorer</h1>
            <form method="POST" action="/start">
                <input type="text" name="username" class="form-control mb-2" placeholder="Enter Username" required>
                <input type="number" name="total" class="form-control mb-2" min="5" max="10" value="5">
                <button type="submit" class="btn btn-primary w-100">Start App</button>
            </form>
        """)

    # RESULTS PAGE
    if session['current_index'] >= session['total_images']:
        return render_template_string(BASE_HTML, content=f"""
            <h1>Finished!</h1>
            <p>Thanks {session['username']}! You liked {session['likes']} out of {session['total_images']} views.</p>
            <a href="/reset" class="btn btn-success">Play Again</a>
        """)

    # PLAYING PAGE
    random_id = random.randint(1, 1000) # Force a random image from Unsplash
    image_url = f"https://picsum.photos/seed/{random_id}/600/400"
    
    return render_template_string(BASE_HTML, content=f"""
        <h4>Image {session['current_index'] + 1} of {session['total_images']}</h4>
        <img src="{image_url}" class="scenic-img">
        <form method="POST" action="/vote">
            <button name="vote" value="yes" class="btn btn-success me-2">Like</button>
            <button name="vote" value="no" class="btn btn-danger">Dislike</button>
        </form>
    """)

@app.route("/start", methods=["POST"])
def start():
    session['username'] = request.form.get('username')
    session['total_images'] = int(request.form.get('total', 5))
    session['current_index'] = 0
    session['likes'] = 0
    return redirect(url_for('home'))

@app.route("/vote", methods=["POST"])
def vote():
    if request.form.get('vote') == 'yes':
        session['likes'] += 1
    session['current_index'] += 1
    return redirect(url_for('home'))

@app.route("/reset")
def reset():
    session.clear()
    return redirect(url_for('home'))

@app.route("/quit")
def quit():
    session.clear()
    return "<h3>App Stopped. You can close this tab or restart the container.</h3>"

if __name__ == "__main__":
    # debug=True tells Flask to watch for file changes and restart itself
    app.run(host="0.0.0.0", port=5000, debug=True)