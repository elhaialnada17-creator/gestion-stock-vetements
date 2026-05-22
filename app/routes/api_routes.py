from flask import Blueprint, jsonify
from app.extensions import db
from app.models.produit import Produit
from app.models.stock import Stock

api = Blueprint('api', __name__)

@api.route('/api/produits', methods=['GET'])
def get_produits():
    """Récupère la liste de tous les produits avec leur stock"""
    produits = Produit.query.join(Stock).all()
    
    result = []
    for produit in produits:
        stock = Stock.query.filter_by(id_produit=produit.id_produit).first()
        result.append({
            'id': produit.id_produit,
            'nom': produit.libelle,
            'reference': produit.reference,
            'quantite': stock.qte if stock else 0,
            'seuil_alerte': stock.seuil_alerte if stock else 5,
            'categorie': produit.categorie.nom if produit.categorie else None
        })
    
    return jsonify(result)

@api.route('/api/statistiques', methods=['GET'])
def get_statistiques():
    """Récupère les statistiques du dashboard"""
    total_produits = Produit.query.count()
    
    stocks_en_alerte = Stock.query.filter(Stock.qte <= Stock.seuil_alerte).all()
    produits_en_alerte = len(stocks_en_alerte)
    
    total_commandes = 0  # À implémenter si nécessaire
    
    return jsonify({
        'total_produits': total_produits,
        'produits_en_alerte': produits_en_alerte,
        'total_commandes': total_commandes
    })
