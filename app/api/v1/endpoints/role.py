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

from app.schemas.role import (
    RoleCreate,
    RoleUpdate,
)

from app.services.role_service import (
    create_role,
    get_roles,
    get_role,
    update_role,
    delete_role,
)

router = APIRouter(
    prefix="/roles",
    tags=["Roles"]
)


@router.post("/")
def create(
    data: RoleCreate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    role = create_role(
        db,
        data,
        user.id
    )

    if role == "exists":
        raise HTTPException(
            status_code=409,
            detail="Role already exists"
        )

    if role == "deleted":
        raise HTTPException(
            status_code=409,
            detail="Role exists but deleted"
        )

    return success_response(
        data=role,
        message="Role created successfully"
    )


@router.get("/")
def read_all(
    is_active: Optional[bool] = None,
    page: Optional[int] = None,
    limit: Optional[int] = None,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):

    response = get_roles(
        db=db,
        is_active=is_active,
        page=page,
        limit=limit,
    )

    roles = response["roles"]

    total = response["total"]

    if page and limit:

        return pagination_response(
            data=roles,
            total=total,
            page=page,
            limit=limit,
            message="Roles fetched successfully"
        )

    return success_response(
        data=roles,
        message="Roles fetched successfully"
    )


@router.get("/list")
def role_list(
    is_active: Optional[bool] = None,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):

    response = get_roles(
        db=db,
        is_active=is_active,
    )

    roles = response["roles"]

    return success_response(
        data=[
            {
                "id": r.id,
                "name": r.name,
            }
            for r in roles
        ],
        message="Role list fetched successfully"
    )


@router.get("/{role_id}")
def read_one(
    role_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    role = get_role(
        db,
        role_id
    )

    if not role:
        raise HTTPException(
            status_code=404,
            detail="Role not found"
        )

    return success_response(
        data=role,
        message="Role fetched successfully"
    )


@router.patch("/{role_id}")
def update(
    role_id: int,
    data: RoleUpdate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    role = update_role(
        db,
        role_id,
        data,
        user.id
    )

    if not role:
        raise HTTPException(
            status_code=404,
            detail="Role not found"
        )

    return success_response(
        data=role,
        message="Role updated successfully"
    )


@router.delete("/{role_id}")
def delete(
    role_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    result = delete_role(
        db,
        role_id,
        user.id
    )

    if not result:
        raise HTTPException(
            status_code=404,
            detail="Role not found"
        )

    return success_response(
        message="Role deleted successfully"
    )