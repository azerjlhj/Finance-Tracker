from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import TransactionCreate, TransactionRead, TransactionUpdate
from app import crud

router = APIRouter(prefix="/api/transactions", tags=["Transactions"])

@router.post(
    "", 
    response_model=TransactionRead, 
    status_code=status.HTTP_201_CREATED
)
def create_transaction(transaction: TransactionCreate, db: Session = Depends(get_db)):
    try:
        return crud.create_transaction(db, transaction)
    except IntegrityError as exc:
        if exc.orig.sqlstate == "23503":
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="The referenced category doesn't exist."
            )
        raise

@router.get(
    "",
    response_model=list[TransactionRead], 
    status_code=status.HTTP_200_OK
)
def get_transactions(db: Session = Depends(get_db)):
    return crud.get_transactions(db)

@router.get(
    "/{transaction_id}",
    response_model=TransactionRead, 
    status_code=status.HTTP_200_OK
)
def get_transaction(transaction_id: int, db: Session = Depends(get_db)):
    transaction = crud.get_transaction(db, transaction_id)
    if transaction is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="The transaction doesn't exist."
        )
    return transaction

@router.patch(
    "/{transaction_id}",
    response_model=TransactionRead, 
    status_code=status.HTTP_200_OK
)
def update_transaction(
    transaction_id: int, 
    transaction: TransactionUpdate, 
    db: Session = Depends(get_db)
):
    try:
        updated_transaction = crud.update_transaction(db, transaction_id, transaction)
    except IntegrityError as exc:
        if exc.orig.sqlstate == "23503":
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="The referenced category doesn't exist."
            )
        raise
    if updated_transaction is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="The transaction doesn't exist."
        )
    return updated_transaction

@router.delete(
    "/{transaction_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_transaction(transaction_id: int, db: Session = Depends(get_db)):
    deleted_transaction = crud.delete_transaction(db, transaction_id)
    if deleted_transaction is False:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="The transaction doesn't exist."
        )
    return