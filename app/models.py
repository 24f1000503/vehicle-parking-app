from flask_sqlalchemy import SQLAlchemy
db=SQLAlchemy(app)
class User(db.Model):
    __tablename__= "user"
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), nullable=False, unique = True)
    password = db.Column(db.String(20), nullable=False)
    name = db.Column(db.String(60), nullable= False)
    address = db.Column(db.String(250), nullable= False)
    pincode = db.Column(db.Integer, nullable= False)
    
class Parking_Lot(db.Model):
    __tablename__= "parking_lot"
    id= db.Column(db.Integer, primary_key= True)
    prime_location_name = db.Column(db.String(250), nullable= False)
    price = db.Column(db.Float, nullable= False)
    address = db.Column(db.String(250), nullable= False)
    pincode = db.Column(db.Integer, nullable= False)
    maximum_spots = db.Column(db.Integer, nullable= False)

class Parking_Spot(db.Model):
    __tablename__= "parking_spot"
    id = db.Column(db.Integer, primary_key = True)
    lot_id = db.Column(db.Integer, db.ForeignKey("parking_lot.id"))
    status= db.Column(db.String(10), nullable= False)

class Reserving_Spot(db.Model):
    __tablename__ = "reserving_spot"
    id= db.Column(db.Integer, primary_key= True)
    spot_id = db.Column(db.Integer, db.ForeignKey("parking_spot.id"))
    user_id = db.Column(db.Integer, db.ForeignKey("parking_lot.id"))
    parking_time = db.Column(db.Date, nullable= False)
    leaving_time = db.Column(db.Date, nullable= False)
    cost = db.Column(db.Float, nullable= False)

class Admin(db.Model):
    __tablename__= "admin"
    id = db.Column(db.Integer, primary_key = True)
    username = db.Column(db.String(50), nullable= False, unique= True)
    password = db.Column(db.String(50), nullable= False)
    name = db.Column(db.String(50), nullable= False)
