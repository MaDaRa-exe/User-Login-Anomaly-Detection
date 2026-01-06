import json
from pathlib import Path

DB_FILE = Path("login_history.json")

def get_user_logins(username):
    if not DB_FILE.exists():
        return []
    return json.loads(DB_FILE.read_text()).get(username, [])

def save_login(username, hour):
    data = {}
    if DB_FILE.exists():
        data = json.loads(DB_FILE.read_text())

    data.setdefault(username, []).append(hour)
    DB_FILE.write_text(json.dumps(data, indent=4))
