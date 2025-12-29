from fastapi import APIRouter, Request, Depends, HTTPException
from domain.user_model import User
from services.user import UserService

router = APIRouter(
)
# Endpoints para la gestion de usuarios

@router.post("/user/", response_model=User)
async def register_user(user_data: User):
    try:
        service = UserService()
        user = service.create_user(user_data)
        return user
    
    except Exception as e:
        return {"message": "Error al crear usuario"}
    
@router.get("/users/", response_model=list[User])
async def get_users():
    service = UserService()
    users = service.get_users()
    return users

   
@router.get("/user/cuil/{cuil}", response_model=User)
async def get_users_by_cuil(cuil: str):
    service = UserService()
    user = service.get_user_by_cuil(cuil)
    if user:
        return user
    else:
        return {"message": "Usuario no encontrado"}
    
@router.put("/user/{user_cuil}",response_model=User)
async def uptdate_user_by_cuil(user_cuil: str, user_data: str):
    service = UserService()
    user = service.update_user(user_cuil, user_data.dict(exclude_unset=True))
    if user:
        return user
    else:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    
@router.delete("/user/{user_cuil}")
async def delete_user_by_cuil(user_cuil: str):
    service = UserService()
    if service.delete_user(user_cuil):
        return {"message": "Usuario eliminado con éxito"}
    else:
        return HTTPException(status_code=404, detail="Usuario No encontrado")
        