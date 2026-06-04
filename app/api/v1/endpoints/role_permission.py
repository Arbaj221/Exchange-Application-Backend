from fastapi import (
    APIRouter,
    Depends,
)

from sqlalchemy.orm import Session

from app.core.dependencies import (
    get_db,
    get_current_user,
)

from app.core.response import success_response

from app.schemas.role_permission import (
    RolePermissionUpsert,
)

from app.services.role_permission_service import (
    upsert_role_permission,
    get_role_permissions,
)

router = APIRouter(
    prefix="/role-permissions",
    tags=["Role Permissions"]
)


@router.get("/")
def read_all(
    role_id: int,

    db: Session = Depends(get_db),

    current_user=Depends(get_current_user),
):

    permissions = get_role_permissions(
        db,
        role_id
    )

    return success_response(
        data=permissions,
        message="Role permissions fetched successfully"
    )


@router.post("/upsert")
def upsert(
    data: RolePermissionUpsert,

    db: Session = Depends(get_db),

    current_user=Depends(get_current_user),
):

    obj = upsert_role_permission(
        db,
        data,
        current_user.id
    )

    return success_response(
        data=obj,
        message="Role permission updated successfully"
    )