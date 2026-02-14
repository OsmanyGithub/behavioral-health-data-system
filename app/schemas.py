from pydantic import BaseModel

# Consumer
class ConsumerCreate(BaseModel):
    name: str
    medicaid_id: str
    insurance_provider: str

# Authorization
class AuthorizationCreate(BaseModel):
    consumer_id: int
    service_type: str

# Service Entry
class ServiceCreate(BaseModel):
    consumer_id: int
    employee_name: str
    service_code: str
    units: int
