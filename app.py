from flask import Flask, request, jsonify, make_response
from flask_cors import CORS

app = Flask(__name__)

# This allows the attacker site to send requests to this server with cookies
# REPLACE the URL below with your actual Attacker Render URL once you have it
CORS(app, supports_credentials=True, origins=["https://csrf-attacker-lab.onrender.com"])

@app.route('/')
def login():
    # This page "logs you in" by giving your browser a session cookie
    resp = make_response("<h1>Facebook Mock: Logged In</h1><p>Your session cookie is set. You are now 'logged in'.</p>")
    # samesite='None' and secure=True are REQUIRED for cross-site requests on Render
    resp.set_cookie('fb_session', 'USER_TOKEN_123', samesite='None', secure=True)
    return resp

@app.route('/api/send_chat', methods=['POST'])
def send_chat():
    # This checks if the 'logged in' cookie is present
    if request.cookies.get('fb_session') == 'USER_TOKEN_123':
        data = request.json
        # This will show up in your Render logs to prove the worm worked
        print(f"!!! WORM DETECTED !!! Message sent to: {data['to']}")
        return jsonify({"status": "success", "sent_to": data['to']}), 200
    
    return jsonify({"status": "unauthorized"}), 403

if __name__ == "__main__":
    app.run()
