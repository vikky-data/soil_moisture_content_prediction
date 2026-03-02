from sqlalchemy import Column, Integer, Float, String 
from base import Base 
from database import engine

class Geo(Base):
    __tablename__="moisture_content_table"

    id = Column(Integer,primary_key=True)
    soil_texture = Column(String)
    dry_density = Column(Float)
    specific_gravity = Column(Float)
    liquid_limit = Column(Integer)
    plastic_limit = Column(Integer)
    maximum_dry_density = Column(Float)
    optimum_moisture_content = Column(Integer)
    compaction_method = Column(String)
    moisture_content = Column(Integer)

class Geotech(Base):
    __tablename__ ="prediction_table"

    id = Column(Integer,primary_key=True)
    soil_texture = Column(String)
    dry_density = Column(Float)
    specific_gravity = Column(Float)
    liquid_limit = Column(Integer)
    plastic_limit = Column(Integer)
    maximum_dry_density = Column(Float)
    optimum_moisture_content = Column(Integer)
    compaction_method = Column(String)
    predicted_value = Column(Integer)

Base.metadata.create_all(bind=engine)
