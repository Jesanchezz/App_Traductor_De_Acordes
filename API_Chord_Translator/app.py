from flask import Flask
from flask_cors import CORS
from routers.chord_translator_route import chord_translator_bp

app = Flask(__name__)
CORS(app, resources={
    r"/translate-chord": {
        "origins": "*",
        "methods": ["POST"],
        "allow_headers": ["Content-Type", "Authorization"],
        "max_age": 3600}})

app.register_blueprint(chord_translator_bp)

if __name__=='__main__':
    app.run(debug=True)