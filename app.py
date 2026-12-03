from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return "<h1>Bonjour depuis ma plateforme PaaS privee !</h1><p>Deploye avec Proxmox, Terraform et Flask.</p>"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
