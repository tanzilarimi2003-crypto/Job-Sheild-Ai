
from database import Base, engine

# Import all models
from models.user import User
from models.cv import CV
from models.history import History


print("Creating database tables...")

Base.metadata.create_all(bind=engine)

print("All database tables created successfully!")
