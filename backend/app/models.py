from datetime import date, datetime
from decimal import Decimal

from sqlalchemy import (
    CheckConstraint,
    Date,
    DateTime,
    ForeignKey,
    Identity,
    Index,
    Integer,
    Numeric,
    String,
    UniqueConstraint,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Category(Base):
    __tablename__ = "categories"
    __table_args__ = (
        CheckConstraint("type = 'income' OR type = 'expense'"),
        UniqueConstraint("name", "type"),
        CheckConstraint(
            "TRIM(name) <> ''",
            name="chk_category_name_not_blank",
        )
    )
    category_id: Mapped[int] = mapped_column(
        Integer,
        Identity(always=True),
        primary_key=True
    )
    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )
    type: Mapped[str] = mapped_column(
        String(10),
        nullable=False
    )
    transactions: Mapped[list["Transaction"]] = relationship(
        back_populates="category",
        passive_deletes="all"
    )

class Transaction(Base):
    __tablename__ = "transactions"
    __table_args__ = (
        CheckConstraint("amount > 0"),
        CheckConstraint(
            "amount <> 'NaN'::NUMERIC",
            name="chk_transaction_amount_not_nan"
        ),
        Index("idx_transactions_transaction_date", "transaction_date"),
        Index("idx_transactions_category_id", "category_id")
    )
    transaction_id: Mapped[int] = mapped_column(
        Integer,
        Identity(always=True),
        primary_key=True
    )
    category_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("categories.category_id", ondelete="RESTRICT"),
        nullable=False
    )
    amount: Mapped[Decimal] = mapped_column(
        Numeric(12, 2),
        nullable=False
    )
    description: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True
    )
    transaction_date: Mapped[date] = mapped_column(
        Date,
        nullable=False
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now()
    )
    category: Mapped["Category"] = relationship(   
        back_populates="transactions"
    )
