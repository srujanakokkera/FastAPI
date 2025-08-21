from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from typing import List
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session  # Correct imports

# SQLAlchemy setup
DATABASE_URL = "mysql+mysqlconnector://root:sruju123@localhost/dbname" # Replace dbname with your actual database name

# Create an engine
engine = create_engine(DATABASE_URL, echo=True)

# Create a base class for models
Base = declarative_base()

# Define Item model (table structure)
class ItemDB(Base):
    __tablename__ = "items"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100))
    description = Column(String(255))
    price = Column(Float)
    tax = Column(Float, nullable=True)

# Create the table in the database (run this once to create the tables)
Base.metadata.create_all(bind=engine)

# Session local for making DB queries
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# FastAPI app setup
app = FastAPI()

# Pydantic model for request validation
class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None

# Dependency to get the database session
def get_db():
    db = SessionLocal()  # This creates the session
    try:
        yield db
    finally:
        db.close()

# POST endpoint to create a single item
@app.post("/items/")
async def create_item(item: Item, db: Session = Depends(get_db)):  # Use Depends to inject DB session
    try:
        db_item = ItemDB(name=item.name, description=item.description, price=item.price, tax=item.tax)
        db.add(db_item)
        db.commit()
        db.refresh(db_item)
        return {"name": db_item.name, "price": db_item.price, "tax": db_item.tax}
    except Exception as e:
        db.rollback()  # Rollback the transaction if there's an error
        raise HTTPException(status_code=500, detail=f"An error occurred: {str(e)}")

# POST endpoint to create multiple items
@app.post("/items/bulk/")
async def create_items(items: List[Item], db: Session = Depends(get_db)):  # Use Depends to inject DB session
    try:
        db_items = [ItemDB(name=item.name, description=item.description, price=item.price, tax=item.tax) for item in items]
        db.bulk_save_objects(db_items)
        db.commit()
        return {"items": [{"name": db_item.name, "price": db_item.price, "tax": db_item.tax} for db_item in db_items]}
    except Exception as e:
        db.rollback()  # Rollback the transaction if there's an error
        raise HTTPException(status_code=500, detail=f"An error occurred: {str(e)}")

