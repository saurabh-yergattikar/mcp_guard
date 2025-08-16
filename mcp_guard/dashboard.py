from flask import Flask, render_template_string, jsonify
from threading import Thread
import time

app = Flask(__name__)
events = []

@app.route("/")
def index():
    return render_template_string('''
    <html><head><title>MCPGuard Dashboard</title></head>
    <body>
        <h1>MCPGuard Security Dashboard</h1>
        <div id="feed"></div>
        <script>
        async function fetchFeed() {
            let resp = await fetch('/feed');
            let data = await resp.json();
            document.getElementById('feed').innerHTML = data.events.map(e => `<div><b>${e[0]}</b>: ${e[1]}</div>`).join('');
        }
        setInterval(fetchFeed, 2000);
        fetchFeed();
        </script>
    </body></html>
    ''')

@app.route("/feed")
def feed():
    return jsonify({'events': events[-50:]})

# Function to log events to dashboard

def log_dashboard_event(event_type, details):
    events.append((event_type, details, time.strftime('%Y-%m-%d %H:%M:%S')))
    if len(events) > 1000:
        del events[:500]

# Run dashboard in background thread
def run_dashboard():
    t = Thread(target=lambda: app.run(port=8080, debug=False, use_reloader=False))
    t.daemon = True
    t.start()