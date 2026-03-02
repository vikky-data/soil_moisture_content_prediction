from pydantic import BaseModel


class User(BaseModel):
    soil_texture : str
    dry_density : float
    specific_gravity : float
    liquid_limit : int 
    plastic_limit : int 
    maximum_dry_density : float
    optimum_moisture_content : int 
    compaction_method : str 



