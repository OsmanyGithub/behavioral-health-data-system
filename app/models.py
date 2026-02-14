from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from .database import Base

class Consumer(Base):
    __tablename__ = "consumers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    medicaid_id = Column(String, unique=True)
    insurance_provider = Column(String)
    eligibility_verified = Column(Boolean, default=False)

class Authorization(Base):
    __tablename__ = "authorizations"

    id = Column(Integer, primary_key=True)
    consumer_id = Column(Integer, ForeignKey("consumers.id"))
    service_type = Column(String)
    approved = Column(Boolean, default=False)

class ServiceEntry(Base):
    __tablename__ = "service_entries"

    id = Column(Integer, primary_key=True)
    consumer_id = Column(Integer)
    employee_name = Column(String)
    service_code = Column(String)
    units = Column(Integer)

class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    npi_number = Column(String)
    wise_number = Column(String)
