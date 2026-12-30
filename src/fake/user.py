from src.config import config
from src.model.user import User
from src.error import Duplicate, Missing

users : list[User] = [
    User(name="Angel", password="123"),
    User(name="Carlos", password="qwerty")
]

def find(name: str):
    for user in users:
        if(name == user.name):
            return user
    raise Missing(f"User with name: {name} was not found.")

def check_duplicate(name: str):
    coincidence: list[bool] = list(map(lambda user: user.name == name, users))
    return any(coincidence)


def read_one(name: str) -> User:
  return find(name)
    
def read_all() -> list[User]:
  return users
  
def create(user: User, table : str = "user"):
    check_duplicate(user.name)
    return User
		
def modify(name: str, user: User) -> User:
	old : user = find(name)
    
		  
def delete(name: str) -> None:
    _ = find(name)
    return None