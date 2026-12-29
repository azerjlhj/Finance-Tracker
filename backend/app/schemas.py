from datetime import date, datetime
from decimal import Decimal
from typing import Annotated, Literal, Self

from pydantic import BaseModel, ConfigDict, Field, StringConstraints, model_validator

# ==========================================
# Reusable Field Types
# ==========================================
CategoryName = Annotated [ 
    str, 
    StringConstraints(
        strip_whitespace=True,
        min_length=1, 
        max_length=100
    )
]
CategoryType = Literal["income", "expense"]
CategoryId = Annotated[
    int,
    Field(gt=0)
]
TransactionAmount = Annotated[
    Decimal,
    Field(
        gt=0,
        max_digits=12,
        decimal_places=2,
        allow_inf_nan=False
    )
]
TransactionDescription = Annotated[
    str,
    StringConstraints(
        strip_whitespace=True,
        max_length=255
    )
]


# ==========================================
# Category Schemas
# ==========================================
class CategoryBase(BaseModel):
    name: CategoryName
    type: CategoryType

class CategoryCreate(CategoryBase):
    pass

class CategoryRead(CategoryBase):
    model_config = ConfigDict(from_attributes=True)
    category_id: int
    
class CategoryUpdate(BaseModel):
    name: CategoryName | None = None
    type: CategoryType | None = None

    @model_validator(mode="after")
    def validate_update(self) -> Self:
        if not self.model_fields_set:
            raise ValueError("At least one field must be provided")
        for field in self.model_fields_set:
            if getattr(self, field) is None:
                raise ValueError(f"{field} cannot be null")
        return self

# ==========================================
# Transaction Schemas
# ==========================================
class TransactionBase(BaseModel):
    category_id: CategoryId
    amount: TransactionAmount
    description: TransactionDescription | None = None
    transaction_date: date

class TransactionCreate(TransactionBase):
    pass

class TransactionRead(TransactionBase):
    model_config = ConfigDict(from_attributes=True)
    transaction_id: int
    created_at: datetime

class TransactionUpdate(BaseModel):
    category_id: CategoryId | None = None
    amount: TransactionAmount | None = None
    description: TransactionDescription | None = None
    transaction_date: date | None = None

    @model_validator(mode="after")
    def validate_update(self) -> Self:
        if not self.model_fields_set:
            raise ValueError("At least one field must be provided")
        for field in self.model_fields_set:
            if getattr(self, field) is None and field != "description":
                raise ValueError(f"{field} cannot be null")
        return self

# ==========================================
# Others
# ==========================================
class ErrorResponse(BaseModel):
    detail: str