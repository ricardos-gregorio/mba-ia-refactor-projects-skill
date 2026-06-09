from flask import Flask
from flask_cors import CORS

from config.settings import DATABASE_PATH, DEBUG, HOST, PORT, SECRET_KEY
from database import close_db, get_db
from middlewares.error_handler import register_error_handlers
from views.routes import bp


def create_app():
    app = Flask(__name__)
    app.config["SECRET_KEY"] = SECRET_KEY
    app.config["DEBUG"] = DEBUG
    app.config["DATABASE_PATH"] = DATABASE_PATH

    CORS(app)
    app.register_blueprint(bp)
    register_error_handlers(app)
    app.teardown_appcontext(close_db)

    return app


app = create_app()

if __name__ == "__main__":
    with app.app_context():
        get_db()
    print("=" * 50)
    print("SERVIDOR INICIADO")
    print(f"Rodando em http://localhost:{PORT}")
    print("=" * 50)
    app.run(host=HOST, port=PORT, debug=DEBUG)
