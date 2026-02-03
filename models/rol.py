'''Esta clase permite que haga los modelos para tipo de rol'''
from sqlalchemy import Colum, Integer, Sttring, Boolean, DateTime, Enum, Date 
from sqlalchemy.orm import relationship 
from config.db import Base 

class Rol(Base):
    '''Clase para especificar tabla de errores''' 
    __tablename__="tbc_roles"

    Id = Colum(Integer, primary_key=True, Index=True)
    nombreRol = Colum(String(15)) 
    
     