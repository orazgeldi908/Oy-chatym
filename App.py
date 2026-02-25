import os
from flask import Flask, render_template_string, request
from flask_socketio import SocketIO, emit

app = Flask(__name__)
app.config['SECRET_KEY'] = 'orazgeldi_secret_2026'
# PythonAnywhere-de SocketIO käte gowşak işläp biler, şonuň üçin 'threading' ulanýarys
socketio = SocketIO(app, cors_allowed_origins="*")

HTML_CODE = """
<!DOCTYPE html>
<html lang="tk">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Orazgeldi Professional Chat</title>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/socket.io/4.0.1/socket.io.js"></script>
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" rel="stylesheet">
    <style>
        :root { --bg: #0b141a; --header: #202c33; --panel: #111b21; --green: #00a884; }
        * { margin:0; padding:0; box-sizing:border-box; font-family: 'Segoe UI', sans-serif; }
        body { background: var(--bg); color: white; height: 100vh; display: flex; justify-content: center; }
        .main { width: 100%; max-width: 600px; background: var(--panel); display: flex; flex-direction: column; position: relative; }
        
        header { background: var(--header); padding: 15px; display: flex; align-items: center; gap: 15px; border-bottom: 1px solid #313d45; }
        #chat { flex: 1; overflow-y: auto; padding: 20px; background-image: url('https://user-images.githubusercontent.com/15075759/28719144-86dc0f70-73b1-11e7-911d-60d70fcded21.png'); display: flex; flex-direction: column; gap: 10px; }
        
        .msg { max-width: 80%; padding: 10px; border-radius: 8px; font-size: 15px; position: relative; }
        .sent { align-self: flex-end; background: #005c4b; }
        .received { align-self: flex-start; background: var(--header); }
        .user { font-size: 11px; color: #ffd700; font-weight: bold; margin-bottom: 5px; display: block; }
        .time { font-size: 10px; opacity: 0.6; float: right; margin-top: 5px; }
        .img-msg { width: 100%; border-radius: 5px; margin-top: 5px; }

        footer { background: var(--header); padding: 10px; display: flex; align-items: center; gap: 10px; }
        input { flex: 1; background: #2a3942; border: none; padding: 12px; border-radius: 20px; color: white; outline: none; }
        .btn { color: var(--green); font-size: 22px; cursor: pointer; border: none; background: none; }

        #login { position: absolute; inset: 0; background: var(--bg); z-index: 100; display: flex; flex-direction: column; align-items: center; justify-content: center; }
        #login input { width: 80%; margin-bottom: 15px; text-align: center; border: 1px solid var(--green); }
    </style>
</head>
<body>
    <div id="login">
        <i class="fas fa-user-circle fa-5x" style="color:var(--green); margin-bottom:20px;"></i>
        <h2>Giriji Paneli</h2><br>
        <input type="text" id="username" placeholder="Adyňyzy ýazyň...">
        <button onclick="start()" style="background:var(--green); border:none; padding:10px 30px; border-radius:20px; font-weight:bold;">Girmek</button>
    </div>

    <div class="main">
        <header>
            <div style="width:40px; height:40px; background:#6a7175; border-radius:50%"></div>
            <div><strong>Janly Chat</strong><br><small style="color:var(--green)">Onlaýn</small></div>
        </header>
        <div id="chat"></div>
        <footer>
            <label class="btn"><i class="fas fa-image"></i><input type="file" id="file" hidden onchange="upImg(this)"></label>
            <input type="text" id="msg" placeholder="Habar ýazyň..." onkeypress="if(event.key=='Enter') send()">
            <button class="btn" onclick="send()"><i class="fas fa-paper-plane"></i></button>
        </footer>
    </div>

    <script>
        const socket = io();
        let user = "";

        function start() {
            user = document.getElementById('username').value;
            if(user) document.getElementById('login').style.display='none';
        }

        function send() {
            const m = document.getElementById('msg');
            if(m.value) {
                socket.emit('msg', {u: user, t: 'text', c: m.value, d: new Date().toLocaleTimeString([], {hour:'2-digit', minute:'2-digit'})});
                m.value = '';
            }
        }

        function upImg(input) {
            const reader = new FileReader();
            reader.onload = (e) => {
                socket.emit('msg', {u: user, t: 'img', c: e.target.result, d: new Date().toLocaleTimeString([], {hour:'2-digit', minute:'2-digit'})});
            };
            reader.readAsDataURL(input.files[0]);
        }

        socket.on('show', (data) => {
            const c = document.getElementById('chat');
            const isMe = data.u === user;
            c.innerHTML += `<div class="msg ${isMe?'sent':'received'}"><span class="user">${data.u}</span>${data.t=='text'?data.c:'<img src="'+data.c+'" class="img-msg">'}<span class="time">${data.d}</span></div>`;
            c.scrollTop = c.scrollHeight;
        });
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML_CODE)

@socketio.on('msg')
def handle(data):
    emit('show', data, broadcast=True)

if __name__ == '__main__':
    # PythonAnywhere-de bu bölek diňe lokal test üçin
    socketio.run(app, debug=True)
