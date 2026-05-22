from app.extensions import db

class LigneCommande(db.Model):
    __tablename__ = 'ligne_commande'
    
    id_ligne = db.Column(db.Integer, primary_key=True)
    id_commande = db.Column(db.Integer, db.ForeignKey('commande.id_commande'), nullable=False)
    id_produit = db.Column(db.Integer, db.ForeignKey('produit.id_produit'), nullable=False)
    qte = db.Column('qte_commandee', db.Integer, nullable=False, default=0)
    qte_recue = db.Column(db.Integer, nullable=False, default=0)
    prix_achat = db.Column(db.Float, nullable=False, default=0.0)
    
    def __repr__(self):
        return f'<LigneCommande {self.id_ligne} - Produit: {self.id_produit}>'
