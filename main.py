from flask import Flask, request, jsonify, render_template_string
import requests

app = Flask(__name__)

AVALAI_API_KEY = "aa-hkxpMhom99crRH3QMDJZ6mywKyt2kEskJ3jX2669w17foIZK"
API_URL = "https://api.avalai.ir/v1/chat/completions"

HTML_PAGE = """
<!DOCTYPE html>
<html lang="fa">
<head>
<meta charset="UTF-8">
<title>EilyaGPT</title>
<style>
body {
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    background: #0f1117;
    color: #fff;
    margin: 0;
    padding: 0;
    display: flex;
    flex-direction: column;
    align-items: center;
}
h2 {
    margin-top: 20px;
    color: #1f6feb;
}
#chatbox {
    width: 90%;
    max-width: 600px;
    height: 500px;
    overflow-y: auto;
    border-radius: 15px;
    background: #161b22;
    margin: 20px 0;
    padding: 15px;
    box-shadow: 0 0 10px rgba(0,0,0,0.5);
}
.message {
    margin: 10px 0;
    padding: 10px 15px;
    border-radius: 20px;
    max-width: 80%;
    word-wrap: break-word;
}
.user {
    background: #1f6feb;
    color: white;
    align-self: flex-end;
}
.bot {
    background: #2c2f36;
    color: #7ee787;
    align-self: flex-start;
}
#input-container {
    width: 90%;
    max-width: 600px;
    display: flex;
    margin-bottom: 20px;
}
#msg {
    flex: 1;
    padding: 10px 15px;
    border-radius: 20px;
    border: none;
    outline: none;
    font-size: 16px;
}
button {
    padding: 10px 20px;
    margin-left: 10px;
    border: none;
    border-radius: 20px;
    background: #1f6feb;
    color: white;
    cursor: pointer;
    font-size: 16px;
}
button:hover {
    background: #2858c2;
}
</style>
</head>
<body>
<h2>🤖 EilyaGPT</h2>
<div id="chatbox"></div>
<div id="input-container">
<input id="msg" type="text" placeholder="پیامت رو بنویس..." />
<button onclick="sendMsg()">ارسال</button>
</div>
<script>
async function sendMsg() {
    const msg = document.getElementById('msg').value;
    if (!msg) return;
    const chatbox = document.getElementById('chatbox');
    const userDiv = document.createElement('div');
    userDiv.className = 'message user';
    userDiv.innerText = msg;
    chatbox.appendChild(userDiv);
    document.getElementById('msg').value = '';
    chatbox.scrollTop = chatbox.scrollHeight;

    const response = await fetch('/chat', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({message: msg})
    });
    const data = await response.json();

    const botDiv = document.createElement('div');
    botDiv.className = 'message bot';
    botDiv.innerText = data.response || data.error;
    chatbox.appendChild(botDiv);
    chatbox.scrollTop = chatbox.scrollHeight;
}
</script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML_PAGE)

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message")
    payload = {
        "model": "gpt-4o",
        "messages": [{"role": "user", "content": user_message}]
    }
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {AVALAI_API_KEY}"
    }
    try:
        resp = requests.post(API_URL, headers=headers, json=payload, timeout=60)
        resp.raise_for_status()
        data = resp.json()
        return jsonify({"response": data["choices"][0]["message"]["content"]})
    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
