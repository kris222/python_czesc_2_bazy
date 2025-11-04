#------------------
# Krzysztof Skwarek
#------------------

from sqlalchemy import create_engine, Column, Integer, String, Float, Boolean, DateTime,ForeignKey, update,delete
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import Session, relationship
from datetime import datetime
import random

# utworzenie nowej bazy experiments.db
engine = create_engine("sqlite:///experiments.db", echo=True)

# klasa bazowa wszystkich klas tabel
Base = declarative_base()

# definicja klasy tabeli Experiment
class Experiment(Base):
    __tablename__ = "experiments"

    id = Column(Integer, primary_key=True)
    title = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    type = Column(Integer)
    finished = Column(Boolean, default=False)

    # relacja jeden do wielu
    data_points = relationship("DataPoint", back_populates="experiment")

# definicja klasy tabeli DataPoint
class DataPoint(Base):
    __tablename__ = "data_points"

    id = Column(Integer, primary_key=True)
    real_value = Column(Float)
    target_value = Column(Float)
    experiment_id = Column(Integer, ForeignKey("experiments.id"))

    # relacja
    experiment = relationship("Experiment", back_populates="data_points")

# utworzenie tabel
Base.metadata.create_all(engine)

# dane do tabeli experiments
with Session(engine) as session:
    # dodanie danych do tabeli experiments
    experiment1 = Experiment(title="Experiment A", type=random.randint(1, 5))
    experiment2 = Experiment(title="Experiment B", type=random.randint(1, 5))  
    session.add_all([experiment1, experiment2])
    session.commit()
    # dodanie danych do tabeli datapoints
    data_points = [DataPoint(real_value=random.random(), target_value=random.random(),experiment=random.choice([experiment1, experiment2]))
            for _ in range(10)  ]
    session.add_all(data_points)

    # uaktualnienie rzeczywistej bazy
    session.commit()

session.close()