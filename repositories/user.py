from domain.user_model import User

class UserRepository:
    
    # Crea un usuario
    
    def create_user(self, data: User):
        try:
            user = User(
                cuil=data.cuil,
                full_name=data.full_name,
                email=data.email,
                type_user=data.type_user,
                legajo=data.legajo,
                active=data.active
            )
            user.save()
            return user
        except Exception as e:
            print(f"Error al crear el usuario: {e}")
            return None
    
    # Obtiene user por cuil
    
    def get_user_by_cuil(self, cuil: str):
        try:
            return User.objects.get(cuil=cuil)
        except User.DoesNotExist:
            return None
        
    # Obtiene user por Query
    
    def get_users(self, query: dict = {}):
        try:
            user = User.objects.filter(**query)
            return user
        except Exception as e:
            print(f"Error al obtener usuarios: {e}")
            return []
        
    # Actualiza user por Id
    
    def update_user_by_cuil(self, user_cuil: str, user_data: dict):
        try:
            user = User.objects.get(__raw__={"cuil": user_cuil})
            user.update(**user_data)
            return user
        except User.DoesNotExist:
            return None
        
    # Elimina user por Id
    
    def delete_user_by_cuil(self, user_cuil: str):
        try:
            user = User.objects(__raw__={"cuil": user_cuil})
            user.delete()
            return True
        except User.DoesNotExist:
            return False
        
        
