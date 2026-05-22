from app.extensions import db
from datetime import datetime

class Commande(db.Model):
    __tablename__ = 'commande'
    
    id_commande = db.Column(db.Integer, primary_key=True)
    id_fournisseur = db.Column(db.Integer, db.ForeignKey('fournisseur.id_fournisseur'), nullable=False)
    date_commande = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    statut = db.Column(db.String(50), nullable=False, default='en_attente')
    date_livraison_prev = db.Column(db.DateTime)
    montant_total = db.Column(db.Float, nullable=False, default=0.0)
    
    # Relation avec LigneCommande
    lignes_commande = db.relationship('LigneCommande', backref='commande', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Commande {self.id_commande} - {self.statut}>'
