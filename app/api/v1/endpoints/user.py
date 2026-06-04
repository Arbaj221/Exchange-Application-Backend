from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import Optional

from app.core.dependencies import (
    get_db,
    get_current_user,
)

from app.core.response import (
    success_response,
    pagination_response,
)

from app.schemas.user import (
    UserCreate,
    UserUpdate,
)

from app.services.user_service import (
    create_user,
    get_user_list,
    get_users,
    get_user,
    update_user,
    delete_user,
)

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


@router.get("/profile")
def get_profile(
    user=Depends(get_current_user)
):
    return success_response(
        data=user,
        message="Profile fetched successfully"
    )


@router.post("/")
def create(
    data: UserCreate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    obj = create_user(
        db,
        data,
        user.id
    )

    if obj == "exists":
        raise HTTPException(
            status_code=409,
            detail="User already exists"
        )

    if obj == "deleted":
        raise HTTPException(
            status_code=409,
            detail="User exists but deleted"
        )

    return success_response(
        data=obj,
        message="User created successfully"
    )


@router.get("/")
def read_all(
    is_active: Optional[bool] = None,
    page: Optional[int] = None,
    search: Optional[str] = None,
    limit: Optional[int] = None,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):

    response = get_users(
        db=db,
        is_active=is_active,
        search=search,
        page=page,
        limit=limit,
    )

    users = response["users"]
    total = response["total"]

    if page and limit:

        return pagination_response(
            data=users,
            total=total,
            page=page,
            limit=limit,
            message="Users fetched successfully"
        )

    return success_response(
        data=users,
        message="Users fetched successfully"
    )

@router.get("/list")
def user_list(
    is_active: Optional[bool] = None,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    users = get_user_list(
        db=db,
        is_active=is_active,
    )

    return success_response(
        data=users,
        message="User list fetched successfully",
    )

@router.get("/{user_id}")
def read_one(
    user_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    obj = get_user(
        db,
        user_id
    )

    if not obj:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return success_response(
        data=obj,
        message="User fetched successfully"
    )


@router.patch("/{user_id}")
def update(
    user_id: int,
    data: UserUpdate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    obj = update_user(
        db,
        user_id,
        data,
        user.id
    )

    if not obj:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return success_response(
        data=obj,
        message="User updated successfully"
    )


@router.delete("/{user_id}")
def delete(
    user_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    result = delete_user(
        db,
        user_id,
        user.id
    )

    if not result:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return success_response(
        message="User deleted successfully"
    )