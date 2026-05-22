from app.extensions import db

class Stock(db.Model):
    __tablename__ = 'stock'
    
    id_stock = db.Column(db.Integer, primary_key=True)
    id_produit = db.Column(db.Integer, db.ForeignKey('produit.id_produit'), nullable=False, unique=True)
    qte = db.Column('qte_disponible', db.Integer, nullable=False, default=0)
    seuil_alerte = db.Column('seuil_minimum', db.Integer, nullable=False, default=5)
    emplacement = db.Column(db.String(100))
    
    @property
    def est_en_alerte(self):
        return self.qte <= self.seuil_alerte
    
    def __repr__(self):
        return f'<Stock {self.id_produit} - Qte: {self.qte}>'
