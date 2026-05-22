from app.extensions import db

class Fournisseur(db.Model):
    __tablename__ = 'fournisseur'
    
    id_fournisseur = db.Column(db.Integer, primary_key=True)
    nom = db.Column(db.String(100), nullable=False)
    telephone = db.Column(db.String(20))
    email = db.Column(db.String(100))
    adresse = db.Column(db.Text)
    
    # Relation avec Commande
    commandes = db.relationship('Commande', backref='fournisseur', lazy=True)
    
    def __repr__(self):
        return f'<Fournisseur {self.nom}>'
