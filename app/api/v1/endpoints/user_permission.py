from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.dependencies import (
    get_db,
    get_current_user,
)

from app.core.response import (
    success_response,
)

from app.schemas.user_permission import (
    UserPermissionUpsert,
)

from app.services.user_permission_service import (
    upsert_user_permission,
    get_user_permissions,
    delete_user_permission,
)

router = APIRouter(
    prefix="/user-permissions",
    tags=["User Permissions"],
)


# UPSERT (ENABLE)
@router.post("/upsert")
def upsert(
    data: UserPermissionUpsert,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    obj = upsert_user_permission(
        db,
        data,
        current_user.id,
    )

    return success_response(
        data=obj,
        message="User permission updated successfully",
    )


# GET USER PERMISSIONS
@router.get("/")
def read_all(
    user_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    permissions = get_user_permissions(
        db,
        user_id,
    )

    return success_response(
        data=permissions,
        message="User permissions fetched successfully",
    )


# DELETE USER OVERRIDE
@router.delete("/")
def delete_permission(
    user_id: int,
    module_permission_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    result = delete_user_permission(
        db,
        user_id,
        module_permission_id,
    )

    if not result:
        raise HTTPException(
            status_code=404,
            detail="Permission not found",
        )

    return success_response(
        message="User permission removed successfully",
    )