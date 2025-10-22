from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
import os


db = SQLAlchemy()
migrate = Migrate()


def create_app():
    app = Flask(__name__)

    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key')
    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///data.db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    migrate.init_app(app, db)

    from .models import Party, Product, Invoice, InvoiceItem, Purchase, PurchaseItem  # noqa: F401

    from .routes import bp as main_bp
    app.register_blueprint(main_bp)

    # Ensure database tables exist when app starts (simple auto-create for MVP)
    with app.app_context():
        db.create_all()

    return app
