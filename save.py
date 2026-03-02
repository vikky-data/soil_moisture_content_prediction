from sqlalchemy.orm import Session 
from db import get_db
from model import Geotech
from schema import User



def save_prediction(data:User,db:Session,new_value:int):


       predict = Geotech(
              
            soil_texture = data.soil_texture,
            dry_density = data.dry_density,
            specific_gravity = data.specific_gravity,
            liquid_limit = data.liquid_limit,
            plastic_limit = data.plastic_limit,
            maximum_dry_density = data.maximum_dry_density,
            optimum_moisture_content = data.optimum_moisture_content,
            compaction_method = data.compaction_method,
            predicted_value = new_value

       )
       
              

       db.add(predict)
       db.commit()

       db.refresh(predict)

     

      

 
    



    
    



