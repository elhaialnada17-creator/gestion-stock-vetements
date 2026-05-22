from flask import Blueprint, render_template
from app.extensions import db
from app.models.produit import Produit
from app.models.stock import Stock
from app.models.commande import Commande
from app.models.categorie import Categorie

dashboard = Blueprint('dashboard', __name__)

@dashboard.route('/')
def index():
    # Calcul des statistiques
    total_produits = Produit.query.count()
    
    # Produits en alerte de stock (qte <= seuil_alerte)
    stocks_en_alerte = Stock.query.filter(Stock.qte <= Stock.seuil_alerte).all()
    produits_en_alerte = len(stocks_en_alerte)
    
    # Récupérer les noms des produits en alerte
    noms_produits_alerte = [stock.produit.libelle for stock in stocks_en_alerte if stock.produit]
    
    total_commandes = Commande.query.count()
    
    # Données pour le graphique : nombre de produits par catégorie
    categories = Categorie.query.all()
    categorie_labels = [cat.nom for cat in categories]
    categorie_counts = [len(cat.produits) for cat in categories]
    
    return render_template('dashboard.html', 
                         total_produits=total_produits,
                         produits_en_alerte=produits_en_alerte,
                         noms_produits_alerte=noms_produits_alerte,
                         total_commandes=total_commandes,
                         categorie_labels=categorie_labels,
                         categorie_counts=categorie_counts)
