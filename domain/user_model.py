import json
from mongoengine import *
from bson.objectid import ObjectId
from connect import get_connect

get_connect()



class User(Document):
    meta = {"collection": "users_instances"}
    cuil = StringField(required=True)
    full_name = StringField(required=True)
    email = StringField(required=False)
    type_user = StringField(required=True)
    legajo = StringField(required=False)
    active = BooleanField(required=True, default=True)
    
    def to_json(self):
        return self.to_mongo()
    