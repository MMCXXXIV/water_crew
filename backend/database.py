from sqlmodel import Session, SQLModel, create_engine

sqlite_url = "sqlite:///waterjob.db"
engine = create_engine(sqlite_url)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session
