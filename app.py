"""
J.A.R.V.I.S. - Python Flask Backend
Run: python app.py
Then open browser to http://localhost:5000
"""

from flask import Flask, request, jsonify, render_template, send_from_directory
from flask_cors import CORS
import anthropic
import datetime
import json
import os
import subprocess
import platform
import webbrowser
import threading
import time
import re

app = Flask(__name__)
CORS(app)

# ── Config ──────────────────────────────────────────────
CONFIG_FILE = "/tmp/jarvis_config.json"

def load_config():
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE) as f:
            return json.load(f)
    return {"api_key": "", "user_name": "Sir", "speech_rate": 1.0, "voice": ""}

def save_config(cfg):
    with open(CONFIG_FILE, "w") as f:
        json.dump(cfg, f, indent=2)

config = load_config()

# ── Routes ───────────────────────────────────────────────

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/config", methods=["GET"])
def get_config():
    safe = {k: v for k, v in config.items() if k != "api_key"}
    safe["has_key"] = bool(config.get("api_key"))
    return jsonify(safe)

@app.route("/api/config", methods=["POST"])
def set_config():
    global config
    data = request.json
    config.update(data)
    save_config(config)
    return jsonify({"status": "ok"})

@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.json
    user_message = data.get("message", "")
    history = data.get("history", [])
    api_key = config.get("api_key", "")
    user_name = config.get("user_name", "Sir")

    if not api_key:
        return jsonify({"error": "No API key configured"}), 400

    # System prompt
    system = f"""You are J.A.R.V.I.S. (Just A Rather Very Intelligent System), an advanced AI assistant.
User name: {user_name}.
Current date/time: {datetime.datetime.now().strftime('%A, %B %d %Y, %I:%M %p')}.
System: {platform.system()} {platform.release()}

Personality: Precise, witty, efficient. Like Tony Stark's AI — slightly formal with dry British humor.

VOICE OUTPUT RULES (critical — responses are read aloud):
- Keep responses SHORT: 1-3 sentences max for simple queries.
- NO markdown, NO bullet points, NO asterisks, NO special characters.
- For lists say: "First... Second... Third..."
- Use {user_name}'s name occasionally for personality.
- Never say "As an AI". You ARE J.A.R.V.I.S.
- For math, give direct numeric answers.
- For longer tasks (writing emails, stories, plans), you may use more sentences.
- Sound confident and intelligent, not sycophantic."""

    try:
        client = anthropic.Anthropic(api_key=api_key)
        messages = history[-14:] if len(history) > 14 else history
        messages.append({"role": "user", "content": user_message})

        response = client.messages.create(
            model="claude-opus-4-5",
            max_tokens=1024,
            system=system,
            messages=messages
        )
        reply = response.content[0].text
        return jsonify({"reply": reply})

    except anthropic.AuthenticationError:
        return jsonify({"error": "Invalid API key. Please check your settings."}), 401
    except anthropic.RateLimitError:
        return jsonify({"error": "Rate limit reached. Please wait a moment."}), 429
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/system", methods=["GET"])
def system_info():
    """Return system info for the HUD display"""
    import psutil
    try:
        cpu = psutil.cpu_percent(interval=0.1)
        mem = psutil.virtual_memory()
        battery = None
        try:
            b = psutil.sensors_battery()
            if b:
                battery = {"percent": round(b.percent), "charging": b.power_plugged}
        except:
            pass
        return jsonify({
            "cpu": round(cpu),
            "memory": round(mem.percent),
            "memory_used": round(mem.used / 1024**3, 1),
            "memory_total": round(mem.total / 1024**3, 1),
            "battery": battery,
            "platform": platform.system(),
            "time": datetime.datetime.now().strftime("%H:%M:%S"),
            "date": datetime.datetime.now().strftime("%A, %d %B %Y")
        })
    except ImportError:
        return jsonify({
            "cpu": 0, "memory": 0,
            "platform": platform.system(),
            "time": datetime.datetime.now().strftime("%H:%M:%S"),
            "date": datetime.datetime.now().strftime("%A, %d %B %Y")
        })

@app.route("/api/open", methods=["POST"])
def open_url():
    """Open a URL in the default browser"""
    url = request.json.get("url", "")
    if url.startswith("http"):
        webbrowser.open(url)
        return jsonify({"status": "opened"})
    return jsonify({"error": "Invalid URL"}), 400

if __name__ == "__main__":
    print("\n" + "="*50)
    print("  J.A.R.V.I.S. Backend Starting...")
    print("="*50)
    print(f"  Platform  : {platform.system()} {platform.release()}")
    print(f"  Config    : {CONFIG_FILE}")
    print(f"  API Key   : {'✓ Configured' if config.get('api_key') else '✗ Not set'}")
    print("="*50)
    print("  Open browser: http://localhost:5000")
    print("  Press Ctrl+C to stop")
    print("="*50 + "\n")

    # Auto-open browser after short delay
    def open_browser():
        time.sleep(1.5)
        webbrowser.open("http://localhost:5000")
    threading.Thread(target=open_browser, daemon=True).start()

    app.run(host="0.0.0.0", port=5000, debug=False)
