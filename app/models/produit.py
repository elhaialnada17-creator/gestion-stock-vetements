from app.extensions import db

class Produit(db.Model):
    __tablename__ = 'produit'
    
    id_produit = db.Column(db.Integer, primary_key=True)
    reference = db.Column(db.String(50), nullable=False, unique=True)
    libelle = db.Column(db.String(200), nullable=False)
    prix_vente = db.Column(db.Float, nullable=False)
    taille = db.Column(db.String(20))
    couleur = db.Column(db.String(50))
    id_categorie = db.Column(db.Integer, db.ForeignKey('categorie.id_categorie'), nullable=False)
    
    # Relations
    stock = db.relationship('Stock', backref='produit', uselist=False, lazy=True)
    lignes_commande = db.relationship('LigneCommande', backref='produit', lazy=True)
    
    def __repr__(self):
        return f'<Produit {self.reference} - {self.libelle}>'
