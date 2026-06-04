from app.db.session import engine
from app.db.base import Base
from app.models import models

def run():
    Base.metadata.create_all(bind=engine)
    print("DB criado/atualizado.")

if __name__ == "__main__":
    run()
