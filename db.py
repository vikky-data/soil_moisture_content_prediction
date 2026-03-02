from database import sessionlocal,engine 
from sqlalchemy.orm import sessionmaker

SessionLocal = sessionmaker(bind=engine)



def get_db():
    db = sessionlocal()
    try:
        yield db
    finally:
        db.close()    