from pydantic import BaseModel, field_validator
from typing import Optional

class ClaimCreate(BaseModel):
    service_date: str
    submitted_procedure: str
    quadrant: Optional[str] = None
    plan_group: str
    subscriber_number: str
    provider_npi: str
    provider_fees: str
    allowed_fees: str
    member_coinsurance: str
    member_copay: str

    @field_validator("submitted_procedure")
    def validate_procedure(cls, v):
        if not v.startswith("D"):
            raise ValueError("submitted_procedure must start with 'D'")
        return v

    @field_validator("provider_npi")
    def validate_npi(cls, v):
        if not (v.isdigit() and len(v) == 10):
            raise ValueError("provider_npi must be a 10-digit number")
        return v
