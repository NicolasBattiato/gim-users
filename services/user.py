from domain.user_model import User
from repositories.user import UserRepository

class UserService:
    def __init__(self):
        self.repository = UserRepository()
        
    def create_user(self, data: User):
        return self.repository.create_user(data)
    
    def get_users(self, query: dict = {}):
        return self.repository.get_users(query)
    
    def get_user_by_cuil(self, cuil: str):
        return self.repository.get_user_by_cuil(cuil)
    
    def update_user(self, user_cuil: str, user_data: str):
        return self.repository.update_user_by_cuil(user_cuil, user_data)
    
    def delete_user(self, user_cuil: str):
        return self.repository.delete_user_by_cuil(user_cuil)
    