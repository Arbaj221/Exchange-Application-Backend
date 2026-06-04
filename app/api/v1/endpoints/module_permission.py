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

from app.schemas.module_permission import (
    ModulePermissionCreate,
    ModulePermissionUpdate,
)

from app.services.module_permission_service import (
    create_module_permission,
    get_module_permissions,
    get_module_permission,
    update_module_permission,
    delete_module_permission,
)

router = APIRouter(
    prefix="/module-permissions",
    tags=["Module Permissions"],
)


# CREATE
@router.post("/")
def create(
    data: ModulePermissionCreate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    obj = create_module_permission(
        db,
        data,
        user.id,
    )

    if obj == "exists":
        raise HTTPException(
            status_code=409,
            detail="Already exists",
        )

    if obj == "deleted":
        raise HTTPException(
            status_code=409,
            detail="Record exists but is deleted. Please restore.",
        )

    return success_response(
        data=obj,
        message="Module permission created successfully",
    )


# GET ALL
@router.get("/")
def read_all(
    search: Optional[str] = None,
    is_active: Optional[bool] = None,
    page: Optional[int] = None,
    limit: Optional[int] = None,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    response = get_module_permissions(
        db=db,
        search=search,
        is_active=is_active,
        page=page,
        limit=limit,
    )

    # Pagination only if page and limit are supplied
    if page and limit:

        return pagination_response(
            data=response["data"],
            total=response["total"],
            page=response["page"],
            limit=response["limit"],
            message="Module permissions fetched successfully",
        )

    return success_response(
        data=response,
        message="Module permissions fetched successfully",
    )


# GET ONE
@router.get("/{obj_id}")
def read_one(
    obj_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    obj = get_module_permission(
        db,
        obj_id,
    )

    if not obj:
        raise HTTPException(
            status_code=404,
            detail="Not found",
        )

    return success_response(
        data=obj,
        message="Module permission fetched successfully",
    )


# UPDATE
@router.patch("/{obj_id}")
def update(
    obj_id: int,
    data: ModulePermissionUpdate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    obj = update_module_permission(
        db,
        obj_id,
        data,
        user.id,
    )

    if obj == "duplicate":
        raise HTTPException(
            status_code=409,
            detail="Permission already exists for this module",
        )

    if not obj:
        raise HTTPException(
            status_code=404,
            detail="Not found",
        )

    return success_response(
        data=obj,
        message="Module permission updated successfully",
    )


# DELETE
@router.delete("/{obj_id}")
def delete(
    obj_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    result = delete_module_permission(
        db,
        obj_id,
        user.id,
    )

    if not result:
        raise HTTPException(
            status_code=404,
            detail="Not found",
        )

    return success_response(
        message="Module permission deleted successfully",
    )