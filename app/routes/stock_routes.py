from flask import Blueprint, render_template, request, flash, redirect, url_for
from app.extensions import db
from app.models.commande import Commande
from app.models.ligne_commande import LigneCommande
from app.models.stock import Stock
from app.models.produit import Produit
from app.models.fournisseur import Fournisseur
import logging

livraisons = Blueprint('livraisons', __name__)
stock = Blueprint('stock', __name__)

@livraisons.route('/livraisons', methods=['GET'])
def liste_commandes():
    commandes = Commande.query.order_by(Commande.date_commande.desc()).all()
    return render_template('liste_commandes.html', commandes=commandes)

@livraisons.route('/livraisons/<int:commande_id>', methods=['GET'])
def reception_form(commande_id):
    commande = Commande.query.get_or_404(commande_id)
    lignes_commande = LigneCommande.query.filter_by(id_commande=commande_id).all()
    
    return render_template('reception.html', commande=commande, lignes_commande=lignes_commande)

@livraisons.route('/livraisons/<int:commande_id>', methods=['POST'])
def reception_submit(commande_id):
    try:
        commande = Commande.query.get_or_404(commande_id)
        lignes_commande = LigneCommande.query.filter_by(id_commande=commande_id).all()
        
        for ligne in lignes_commande:
            qte_recue = request.form.get(f'qte_recue_{ligne.id_produit}')
            
            if qte_recue is not None and qte_recue != '':
                qte_recue = int(qte_recue)
                
                if qte_recue >= 0:
                    # Mettre à jour la quantité reçue dans la ligne de commande
                    ligne.qte_recue = qte_recue
                    
                    # Récupérer le stock correspondant
                    stock = Stock.query.filter_by(id_produit=ligne.id_produit).first()
                    
                    if stock:
                        # Ajouter la quantité reçue au stock existant
                        stock.qte += qte_recue
                    else:
                        # Créer un nouveau stock si inexistant
                        stock = Stock(
                            id_produit=ligne.id_produit,
                            qte=qte_recue,
                            seuil_alerte=5,
                            emplacement='Défaut'
                        )
                        db.session.add(stock)
        
        # Changer le statut de la commande
        commande.statut = "Livrée"
        
        # Commit unique à la fin de la boucle (transaction atomique)
        db.session.commit()
        
        flash('Réception enregistrée avec succès!', 'success')
        return redirect(url_for('dashboard.index'))
        
    except Exception as e:
        # Rollback en cas d'erreur
        db.session.rollback()
        logging.error(f"Erreur lors de la réception: {str(e)}")
        flash(f'Erreur lors de la réception: {str(e)}', 'danger')
        return redirect(url_for('livraisons.reception_form', commande_id=commande_id))

@stock.route('/stock', methods=['GET'])
def liste_stock():
    stocks = Stock.query.join(Produit).all()
    return render_template('liste_stock.html', stocks=stocks)

@stock.route('/fournisseurs', methods=['GET'])
def liste_fournisseurs():
    fournisseurs = Fournisseur.query.all()
    return render_template('liste_fournisseurs.html', fournisseurs=fournisseurs)
