from sqlalchemy import Float, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column
from app.core.database import Base
class Lead(Base):
    __tablename__="leads"
    id:Mapped[int]=mapped_column(Integer,primary_key=True)
    name:Mapped[str]=mapped_column(String(140),index=True)
    company:Mapped[str]=mapped_column(String(140),index=True)
    email:Mapped[str]=mapped_column(String(180))
    source:Mapped[str]=mapped_column(String(60),default="website")
    employees:Mapped[int]=mapped_column(Integer,default=1)
    budget:Mapped[float]=mapped_column(Float,default=0)
    engagement:Mapped[int]=mapped_column(Integer,default=0)
    status:Mapped[str]=mapped_column(String(40),default="new")
class Deal(Base):
    __tablename__="deals"
    id:Mapped[int]=mapped_column(Integer,primary_key=True)
    title:Mapped[str]=mapped_column(String(180))
    value:Mapped[float]=mapped_column(Float)
    stage:Mapped[str]=mapped_column(String(40),default="qualification")
    probability:Mapped[int]=mapped_column(Integer,default=20)
class Task(Base):
    __tablename__="tasks"
    id:Mapped[int]=mapped_column(Integer,primary_key=True)
    title:Mapped[str]=mapped_column(String(180))
    owner:Mapped[str]=mapped_column(String(100))
    status:Mapped[str]=mapped_column(String(30),default="open")
class Note(Base):
    __tablename__="notes"
    id:Mapped[int]=mapped_column(Integer,primary_key=True)
    entity_type:Mapped[str]=mapped_column(String(30))
    entity_id:Mapped[int]=mapped_column(Integer)
    content:Mapped[str]=mapped_column(Text)
