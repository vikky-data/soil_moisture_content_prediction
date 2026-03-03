from sqlalchemy import create_engine
from sqlalchemy.orm import session,sessionmaker

engine = create_engine("sqlite:///./geotech.db",connect_args={"check_same_thread":False})

sessionlocal = sessionmaker(autoflush=False,autocommit=False,bind=engine)

session = sessionlocal() 