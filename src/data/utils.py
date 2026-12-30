from src.data.session import get_db, User, Base, engine, session
from src.data.book import Book
from src.model.book import Book as BookModel

sentinel : BookModel = BookModel(id=0,title='<sentinel>',author='<sentinel>',isbn='')

def init_db():
 db = session()
 Base.metadata.create_all(bind=engine) # Crea la base de datos si no existe.
 count = db.query(User).count() # retorna la cantidad de instancias
 count2 = db.query(Book).count()
 # db.add(Book(**sentinel.model_dump())) # Adding a sentinel value?
 """ print(f"Iniciando base de datos con {count} elementos.")
 if count == 0: # comprobamos que estaba vacía
  print("Esta vacio, creando los elementos")
  for product in products:
   db.add(database_models.Product(**product.model_dump())) # Modelo pydantic a modelo de base de datos y lo añadimos en la base de datos.
   db.commit() """

