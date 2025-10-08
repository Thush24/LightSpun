import uuid
from typing import Optional
from sqlmodel import SQLModel, Field

class Claim(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    claim_id: str = Field(default_factory=lambda: str(uuid.uuid4()), index=True)
    service_date: str
    submitted_procedure: str
    quadrant: Optional[str] = None
    plan_group: str
    subscriber_number: str
    provider_npi: str = Field(index=True)
    provider_fees: float
    allowed_fees: float
    member_coinsurance: float
    member_copay: float
    net_fee: float
