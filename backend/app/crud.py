from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from .models import Category, Transaction
from .schemas import (
    CategoryCreate,
    CategoryUpdate,
    TransactionCreate,
    TransactionUpdate,
)


# ==========================================
# Category CRUD Functions
# ==========================================
def create_category(db: Session, category: CategoryCreate) -> Category:
    db_category = Category(**category.model_dump())
    db.add(db_category)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise
    
    db.refresh(db_category)
    return db_category

def get_category(db: Session, category_id: int) -> Category | None:
    return db.get(Category, category_id)

def get_categories(db: Session) -> list[Category]:
    statement = select(Category)
    return list(db.scalars(statement).all())

def update_category(
    db: Session,
    category_id: int,
    category: CategoryUpdate
) -> Category | None:
    db_category = get_category(db, category_id)
    if db_category is None:
        return None
    fields = category.model_dump(exclude_unset=True)
    for key, value in fields.items():
        setattr(db_category, key, value)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise
    db.refresh(db_category)
    return db_category


def delete_category(db: Session, category_id: int) -> bool:
    db_category = get_category(db, category_id)
    if db_category is None:
        return False
    db.delete(db_category)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise
    return True

# ==========================================
# Transaction CRUD Functions
# ==========================================

def create_transaction(
    db: Session, 
    transaction: TransactionCreate
) -> Transaction:
    db_transaction = Transaction(**transaction.model_dump())
    db.add(db_transaction)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise
    
    db.refresh(db_transaction)
    return db_transaction


def get_transaction(db: Session, transaction_id: int) -> Transaction | None:
    return db.get(Transaction, transaction_id)

def get_transactions(db: Session) -> list[Transaction]:
    statement = select(Transaction)
    return list(db.scalars(statement).all())


def update_transaction(
    db: Session,
    transaction_id: int,
    transaction: TransactionUpdate
) -> Transaction | None:
    db_transaction = get_transaction(db, transaction_id)
    if db_transaction is None:
        return None
    fields = transaction.model_dump(exclude_unset=True)
    for key, value in fields.items():
        setattr(db_transaction, key, value)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise
    db.refresh(db_transaction)
    return db_transaction


def delete_transaction(db: Session, transaction_id: int) -> bool:
    db_transaction = get_transaction(db, transaction_id)
    if db_transaction is None:
        return False
    db.delete(db_transaction)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise
    return True