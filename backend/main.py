from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
import models, database

app = FastAPI()

# Create tables
models.Base.metadata.create_all(bind=database.engine)

@app.get("/")
def root():
    return {"message": "API running"}

@app.get("/products")
def get_products(db: Session = Depends(database.get_db)):
    return db.query(models.Product).all()

@app.post("/products")
def add_product(name: str, price: float, db: Session = Depends(database.get_db)):
    product = models.Product(name=name, price=price)
    db.add(product)
    db.commit()
    db.refresh(product)
    return product