from flask import Flask

app = Flask(__name__)

pagina = """
<h1>Controle Arduino</h1>

<button onclick="fetch('/ligar')">
Ligar
</button>

<button onclick="fetch('/desligar')">
Desligar
</button>
"""

@app.route("/")
def home():
    return pagina

@app.route("/ligar")
def ligar():
    print("LIGAR")
    return "OK"

@app.route("/desligar")
def desligar():
    print("DESLIGAR")
    return "OK"

app.run(host="0.0.0.0", port=5000)