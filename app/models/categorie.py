from app.extensions import db

class Categorie(db.Model):
    __tablename__ = 'categorie'
    
    id_categorie = db.Column(db.Integer, primary_key=True)
    nom = db.Column('libelle_categorie', db.String(100), nullable=False)
    description = db.Column(db.Text)
    
    # Relation avec Produit
    produits = db.relationship('Produit', backref='categorie', lazy=True)
    
    def __repr__(self):
        return f'<Categorie {self.nom}>'
