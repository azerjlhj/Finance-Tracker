from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import CategoryCreate, CategoryRead, CategoryUpdate
from app import crud

router = APIRouter(prefix="/api/categories", tags=["Categories"])

@router.post(
    "", 
    response_model=CategoryRead, 
    status_code=status.HTTP_201_CREATED
)
def create_category(category: CategoryCreate, db: Session = Depends(get_db)):
    try:
        return crud.create_category(db, category)
    except IntegrityError as exc:
        if exc.orig.sqlstate == "23505":
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="A category with this name and type already exists."
            )
        raise

@router.get(
    "",
    response_model=list[CategoryRead], 
    status_code=status.HTTP_200_OK
)
def get_categories(db: Session = Depends(get_db)):
    return crud.get_categories(db)

@router.get(
    "/{category_id}",
    response_model=CategoryRead, 
    status_code=status.HTTP_200_OK
)
def get_category(category_id: int, db: Session = Depends(get_db)):
    category = crud.get_category(db, category_id)
    if category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="The category doesn't exist."
        )
    return category

@router.patch(
    "/{category_id}",
    response_model=CategoryRead, 
    status_code=status.HTTP_200_OK
)
def update_category(
    category_id: int, 
    category: CategoryUpdate, 
    db: Session = Depends(get_db)
):
    try:
        updated_category = crud.update_category(db, category_id, category)
    except IntegrityError as exc:
        if exc.orig.sqlstate == "23505":
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="A category with this name and type already exists."
            )
        raise
    if updated_category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="The category doesn't exist."
        )
    return updated_category

@router.delete(
    "/{category_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_category(category_id: int, db: Session = Depends(get_db)):
    try:
        deleted_category = crud.delete_category(db, category_id)
    except IntegrityError as exc:
        if exc.orig.sqlstate == "23503":
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Cannot delete a category associated with existing transactions."
            )
        raise
    if not deleted_category:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="The category doesn't exist."
        )
    return