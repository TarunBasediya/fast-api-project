from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from database import Base

class Task(Base):
    __tablename__="tasks"

    id:Mapped[int] = mapped_column(primary_key=True)
    title:Mapped[str]=mapped_column(String(100))
    done:Mapped[bool]=mapped_column(default=False)

    

class User(Base):
    __tablename__="users"

    id:Mapped[int] = mapped_column(primary_key=True)
    name:Mapped[str]=mapped_column(String(100))
    email:Mapped[str]=mapped_column(String(100))
    password:Mapped[str]=mapped_column(String(100))