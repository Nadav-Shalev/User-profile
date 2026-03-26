# User Profile Web App

## Assignment

Build a small web app that displays a user's profile including name, username, email, bio, profile picture, and a list of posts.

![Assignment](Assignment_1.png)

## Installation

1. Make sure you have **Python 3** installed.

2. Install the required packages:

```bash
cd userprofile-backend
pip install -r requirements.txt
```

The dependencies are:
- `flask` — web framework
- `flask-cors` — cross-origin support
- `requests` — HTTP requests to external APIs
- `python-dotenv` — environment variables

## Run

Start the Flask server:

```bash
cd userprofile-backend
python app.py
```

Open in browser: **http://localhost:5000**

## Implementation

- **Backend** (`userprofile-backend/app.py`) — Flask server that fetches user data and posts from [JSONPlaceholder](https://jsonplaceholder.typicode.com) API, and generates avatar URLs using [DiceBear](https://www.dicebear.com). Serves the frontend HTML and static files.

- **Frontend** (`userprofile-frontend/`) — HTML, CSS, and JavaScript. On page load, `script.js` calls the Flask API and dynamically fills in the user profile and posts.

## Choosing a User

Change the user ID in the URL (users 1–10 are available):

- `http://localhost:5000/user/1` — User 1
- `http://localhost:5000/user/5` — User 5
- `http://localhost:5000/user/10` — User 10

Going to `http://localhost:5000/` will redirect to `/user/1` by default.
