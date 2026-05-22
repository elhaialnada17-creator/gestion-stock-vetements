from flask import Flask
from app.extensions import db, login_manager, bcrypt
from app.routes.dashboard_routes import dashboard
from app.routes.stock_routes import livraisons, stock
from app.routes.api_routes import api

# Importer tous les modèles pour que SQLAlchemy puisse les enregistrer
from app.models.categorie import Categorie
from app.models.produit import Produit
from app.models.stock import Stock
from app.models.fournisseur import Fournisseur
from app.models.commande import Commande
from app.models.ligne_commande import LigneCommande

def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://postgres:nada2008@localhost:5432/gestion__stock_vetement'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SECRET_KEY'] = 'fashion_maroc_secret_key_2026'
    
    # Initialisation des extensions
    db.init_app(app)
    # login_manager.init_app(app)  # Commenté temporairement - pas besoin d'authentification pour le Dashboard
    bcrypt.init_app(app)
    
    # Enregistrement des Blueprints
    app.register_blueprint(dashboard)
    app.register_blueprint(livraisons)
    app.register_blueprint(stock)
    app.register_blueprint(api)
    
    return app