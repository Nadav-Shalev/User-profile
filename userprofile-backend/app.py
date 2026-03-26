import os
from flask import Flask, jsonify, send_from_directory, redirect
from flask_cors import CORS
import requests

FRONTEND_DIR = os.path.join(os.path.dirname(__file__), '..', 'userprofile-frontend')

app = Flask(__name__, static_folder=FRONTEND_DIR, static_url_path='/static')
CORS(app)

# ─── Config ───────────────────────────────────────────────────────────────────
DEFAULT_USER_ID = 1
BASE_URL = "https://jsonplaceholder.typicode.com"
DICEBEAR_URL = "https://api.dicebear.com/7.x/avataaars/svg"

# ─── Debug User (Pikachu) ────────────────────────────────────────────────────
PIKACHU_USER = {
    "name": "Pikachu",
    "username": "picka1234",
    "email": "pickapicka@example.com",
    "bio": "Pika pika! Shocking the world one thunderbolt at a time.",
    "avatar": "https://images-wixmp-ed30a86b8c4ca887773594c2.wixmp.com/f/fe58bbba-fabe-4ca9-a574-04bb6f4d453d/d4j47k3-8983fc90-50e8-47ee-a08c-e7a31e7401ab.jpg/v1/fit/w_466,h_466,q_70,strp/pikachu_profile_picture_by_ssjlinkoot_d4j47k3-375w-2x.jpg?token=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJ1cm46YXBwOjdlMGQxODg5ODIyNjQzNzNhNWYwZDQxNWVhMGQyNmUwIiwiaXNzIjoidXJuOmFwcDo3ZTBkMTg4OTgyMjY0MzczYTVmMGQ0MTVlYTBkMjZlMCIsIm9iaiI6W1t7ImhlaWdodCI6Ijw9NDY2IiwicGF0aCI6Ii9mL2ZlNThiYmJhLWZhYmUtNGNhOS1hNTc0LTA0YmI2ZjRkNDUzZC9kNGo0N2szLTg5ODNmYzkwLTUwZTgtNDdlZS1hMDhjLWU3YTMxZTc0MDFhYi5qcGciLCJ3aWR0aCI6Ijw9NDY2In1dXSwiYXVkIjpbInVybjpzZXJ2aWNlOmltYWdlLm9wZXJhdGlvbnMiXX0.4Wis4IJM9ZFTO3ZrpYl-ZFNg3yjhVkZO8JiozP4NKI0"
}

PIKACHU_POSTS = [
    {"title": "Just learned Thunderbolt!", "body": "Pika pika! Today Ash taught me a new move. I can now zap anything within 100 meters. Watch out Team Rocket!"},
    {"title": "Ketchup is the best food", "body": "I don't care what anyone says. Ketchup bottles are the greatest invention of all time. Pika!"}
]
# ──────────────────────────────────────────────────────────────────────────────

def fetch_user(user_id):
    response = requests.get(f"{BASE_URL}/users/{user_id}")
    return response.json()

def fetch_posts(user_id):
    response = requests.get(f"{BASE_URL}/posts", params={"userId": user_id})
    return response.json()

@app.route('/')
def index():
    return redirect('/user/1')

@app.route('/user/<int:user_id>')
def user_page(user_id):
    return send_from_directory(FRONTEND_DIR, 'index.html')

@app.route('/user/<path:filename>')
def user_static(filename):
    return send_from_directory(FRONTEND_DIR, filename)

@app.route('/api/user/<int:user_id>')
def get_user(user_id):
    if user_id == 999:
        return jsonify(PIKACHU_USER)
    user = fetch_user(user_id)
    if not user.get("name"):
        return jsonify({"error": "User not found"}), 404
    return jsonify({
        "name": user.get("name"),
        "username": user.get("username"),
        "email": user.get("email"),
        "bio": user.get("company", {}).get("catchPhrase", ""),
        "avatar": f"{DICEBEAR_URL}?seed={user.get('username')}"
    })

@app.route('/api/posts/<int:user_id>')
def get_posts(user_id):
    if user_id == 999:
        return jsonify(PIKACHU_POSTS)
    user = fetch_user(user_id)
    if not user.get("name"):
        return jsonify({"error": "User not found"}), 404
    posts = fetch_posts(user_id)
    return jsonify([{"title": post.get("title"), "body": post.get("body")} for post in posts])

if __name__ == '__main__':
    app.run(debug=True)