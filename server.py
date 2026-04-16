import os
from flask import Flask, jsonify
from livekit.api import AccessToken, VideoGrants
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__, static_folder="frontend")

@app.route("/")
def index():
    return app.send_static_file("index.html")

@app.route("/api/token", methods=["GET"])
def get_token():
    # Define capabilities the user gets when connecting to the LiveKit Room
    grant = VideoGrants(room_join=True, room="marcus-room")
    
    # Generate an ephemeral secure access token for the browser
    # the frontend uses this so we don't expose API secrets directly to the browser
    token = AccessToken(
        os.getenv("LIVEKIT_API_KEY"),
        os.getenv("LIVEKIT_API_SECRET")
    ).with_identity("Boss").with_name("Boss").with_grants(grant).to_jwt()
    
    return jsonify({
        "token": token, 
        "url": os.getenv("LIVEKIT_URL")
    })

if __name__ == "__main__":
    print("\n" + "="*50)
    print("🌐 Marcus WebRTC Token Server Initialized")
    print("-> Please open http://localhost:5001 in your browser.")
    print("="*50 + "\n")
    app.run(port=5001, debug=False)
