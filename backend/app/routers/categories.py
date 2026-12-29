from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Path, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app import crud
from app.database import get_db
from app.exceptions import FOREIGN_KEY_VIOLATION, UNIQUE_VIOLATION, get_sqlstate
from app.schemas import CategoryCreate, CategoryRead, CategoryUpdate, ErrorResponse

router = APIRouter(prefix="/api/categories", tags=["Categories"])


@router.post(
    "",
    response_model=CategoryRead,
    status_code=status.HTTP_201_CREATED,
    responses={
        409: {
            "model": ErrorResponse,
            "description": "Category with this name and type already exists.",
        }
    },
)
def create_category(category: CategoryCreate, db: Session = Depends(get_db)):
    try:
        return crud.create_category(db, category)
    except IntegrityError as exc:
        if get_sqlstate(exc) == UNIQUE_VIOLATION:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="A category with this name and type already exists.",
            )
        raise


@router.get("", response_model=list[CategoryRead], status_code=status.HTTP_200_OK)
def get_categories(db: Session = Depends(get_db)):
    return crud.get_categories(db)


@router.get(
    "/{category_id}",
    response_model=CategoryRead,
    status_code=status.HTTP_200_OK,
    responses={404: {"model": ErrorResponse, "description": "Category not found."}},
)
def get_category(
    category_id: Annotated[int, Path(gt=0)], db: Session = Depends(get_db)
):
    category = crud.get_category(db, category_id)
    if category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="The category doesn't exist."
        )
    return category


@router.patch(
    "/{category_id}",
    response_model=CategoryRead,
    status_code=status.HTTP_200_OK,
    responses={
        404: {"model": ErrorResponse, "description": "Category not found."},
        409: {
            "model": ErrorResponse,
            "description": "Category with this name and type already exists.",
        },
    },
)
def update_category(
    category_id: Annotated[int, Path(gt=0)],
    category: CategoryUpdate,
    db: Session = Depends(get_db),
):
    try:
        updated_category = crud.update_category(db, category_id, category)
    except IntegrityError as exc:
        if get_sqlstate(exc) == UNIQUE_VIOLATION:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="A category with this name and type already exists.",
            )
        raise
    if updated_category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="The category doesn't exist."
        )
    return updated_category


@router.delete(
    "/{category_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    responses={
        404: {"model": ErrorResponse, "description": "Category not found."},
        409: {
            "model": ErrorResponse,
            "description": "Category is associated with existing transactions.",
        },
    },
)
def delete_category(
    category_id: Annotated[int, Path(gt=0)], db: Session = Depends(get_db)
):
    try:
        deleted_category = crud.delete_category(db, category_id)
    except IntegrityError as exc:
        if get_sqlstate(exc) == FOREIGN_KEY_VIOLATION:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Cannot delete a category associated with existing transactions.",
            )
        raise
    if not deleted_category:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="The category doesn't exist."
        )
