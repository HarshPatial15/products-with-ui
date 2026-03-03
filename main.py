from fastapi import Depends , FastAPI
from models import Product
from database import session , engine
import database_models
from sqlalchemy .orm import Session

app = FastAPI()
database_models.Base.metadata.create_all(bind=engine)
@app.get("/")
def greet() :
    return("Hello, World!")  

products = [
    Product(id="1", name="Laptop", description="A high-performance laptop", price=999.99, quantity=10),
    Product(id="2", name="Smartphone", description="A latest model smartphone", price=499.99, quantity=20),
    Product(id="3", name="Headphones", description="Noise-cancelling headphones", price=199.99, quantity=15),
    Product(id="4", name="Smartwatch", description="A smartwatch with various features", price=299.99, quantity=5),
]

def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()

def init_db():
    db = session()
    count = db.query(database_models.Product).count
    if count == 0: 
        for product in products:
            db.add(database_models.Product(**product.model_dump()))
        db.commit()
init_db()


@app.get("/products")
def get_all_products(db: Session = Depends(get_db)) :
    #db = session()
    db_products = db.query(database_models.Product).all()
    return products

@app.get("/product/{id}")
def get_product_by_id(id: int) :
    for product in products :
        if product.id == id :
            return product
    return {"message": "Product not found"}

@app.post("/product")
def add_product(product: Product) :
    products.append(product)
    return {"message": "Product added successfully"}

@app.put("/product")
def update_product(id: int , product: Product) :
    for i in range(len(products)) :
        if products[i].id == id :
            products[i] = product
            return {"message": "Product updated successfully"}
    return {"message": "Product not found"}

@app.delete("/product")
def delete_product(id: int) :
    for i in range(len(products)) :
        if products[i].id == id :
            del products[i]
            return {"message": "Product deleted successfully"}
    return {"message": "Product not found"}