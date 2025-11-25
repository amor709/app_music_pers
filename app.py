from flask import Flask, render_template
from config import DevelepmentConfig, ProductionConfig

from albumes.rutas import album_bp


app = Flask(__name__)
app.register_blueprint(album_bp)

@app.route('/')
def home():
    return render_template(
        'index.html',
    )

if __name__ == '__main__':
    app.run(debug=True)

