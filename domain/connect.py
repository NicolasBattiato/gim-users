import os
from mongoengine import connect, Document, StringField, IntField

def get_connect():
    try:
        db = "gim"
        return connect(db, host="localhost", port=28017)
    
    except Exception as e:
        return {"message": e}