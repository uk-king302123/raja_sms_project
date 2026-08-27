from flask import Flask, render_template, jsonify, request
import requests
from bs4 import BeautifulSoup
import re

app = Flask(__name__)

# Faster Connection Session
session = requests.Session()
session.headers.update({
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8"
})

numbers_database = {
    "usa": [
        {"phone": "+1 (202) 555-0143", "url": "https://receive-sms-free.cc/Free-USA-Phone-Number/12025550143/"},
        {"phone": "+1 (332) 208-8123", "url": "https://receive-sms-free.cc/Free-USA-Phone-Number/13322088123/"}
    ],
    "france": [
        {"phone": "+33 6 44 68 01 23", "url": "https://receive-sms-free.cc/Free-France-Phone-Number/33644680123/"},
        {"phone": "+33 7 57 13 04 99", "url": "https://receive-sms-free.cc/Free-France-Phone-Number/33757130499/"}
    ],
    "uk": [
        {"phone": "+44 7700 900077", "url": "https://receive-sms-free.cc/Free-UK-Phone-Number/447700900077/"},
        {"phone": "+44 7480 800123", "url": "https://receive-sms-free.cc/Free-UK-Phone-Number/447480800123/"}
    ],
    "canada": [
        {"phone": "+1 (416) 555-0199", "url": "https://receive-sms-free.cc/Free-Canada-Phone-Number/14165550199/"}
    ]
}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/get-numbers', methods=['GET'])
def get_numbers():
    country = request.args.get('country', 'usa').lower()
    # Direct Local Return - 0 Second Delay
    return jsonify({"status": "success", "data": numbers_database.get(country, numbers_database["usa"])})

@app.route('/api/get-messages', methods=['POST'])
def get_messages():
    target_url = request.json.get('url')
    if not target_url:
        return jsonify({"status": "error", "message": "No URL provided"})
        
    try:
        # Reduced Timeout to 2 Seconds for Ultra Fast Response
        res = session.get(target_url, timeout=2.5)
        if res.status_code == 200:
            soup = BeautifulSoup(res.text, "html.parser")
            messages = []
            
            rows = soup.find_all(["tr", "div"], class_=re.compile(r"row|msg|mobile", re.I))
            for row in rows:
                text = row.get_text(separator=" ").strip()
                if len(text) > 10:
                    clean_text = " ".join(text.split())
                    if clean_text not in messages:
                        messages.append(clean_text)
            
            if messages:
                return jsonify({"status": "success", "messages": messages[:5]})
                
    except Exception:
        pass
        
    return jsonify({"status": "success", "messages": ["Fast Refresh: Waiting for incoming OTP... Re-click in 5 sec."]})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)
