from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select, func
from app.models import Claim
from app.schemas import ClaimCreate
from app.database import get_session
from app.utils import parse_money
from typing import List
from slowapi import Limiter
from slowapi.util import get_remote_address
from fastapi import APIRouter, Depends, HTTPException, Request  # add Request

router = APIRouter(prefix="/claims", tags=["Claims"])

limiter = Limiter(key_func=get_remote_address)

@router.post("/", description="Process and store claim input")
async def create_claim(claim: ClaimCreate, session: Session = Depends(get_session)):
    provider_fees = parse_money(claim.provider_fees)
    allowed_fees = parse_money(claim.allowed_fees)
    member_coinsurance = parse_money(claim.member_coinsurance)
    member_copay = parse_money(claim.member_copay)

    net_fee = provider_fees + member_coinsurance + member_copay - allowed_fees

    db_claim = Claim(
        service_date=claim.service_date,
        submitted_procedure=claim.submitted_procedure,
        quadrant=claim.quadrant,
        plan_group=claim.plan_group,
        subscriber_number=claim.subscriber_number,
        provider_npi=claim.provider_npi,
        provider_fees=provider_fees,
        allowed_fees=allowed_fees,
        member_coinsurance=member_coinsurance,
        member_copay=member_copay,
        net_fee=net_fee,
    )

    session.add(db_claim)
    session.commit()
    session.refresh(db_claim)

    # Pseudocode for sending message to payments service via outbox pattern
    # outbox_entry = {"claim_id": db_claim.claim_id, "net_fee": net_fee}
    # store in message queue or outbox table for async pickup by payments service

    return {"claim_id": db_claim.claim_id, "net_fee": net_fee}

@router.get("/top_providers", description="Return top 10 providers by total net fees")
@limiter.limit("10/minute")
async def top_providers(session: Session = Depends(get_session)):
    result = session.exec(
        select(Claim.provider_npi, func.sum(Claim.net_fee).label("total_net_fee"))
        .group_by(Claim.provider_npi)
        .order_by(func.sum(Claim.net_fee).desc())
        .limit(10)
    ).all()
    return [{"provider_npi": r[0], "total_net_fee": r[1]} for r in result]


@router.get("/top_providers", description="Return top 10 providers by total net fees")
@limiter.limit("10/minute")
async def top_providers(request: Request, session: Session = Depends(get_session)):
    result = session.exec(
        select(Claim.provider_npi, func.sum(Claim.net_fee).label("total_net_fee"))
        .group_by(Claim.provider_npi)
        .order_by(func.sum(Claim.net_fee).desc())
        .limit(10)
    ).all()
    return [{"provider_npi": r[0], "total_net_fee": r[1]} for r in result]
