from sqlalchemy.orm import Session

from app.models.role import Role


def create_role(db: Session, data, user_id: int):
    existing = db.query(Role).filter(Role.name.ilike(data.name)).first()

    if existing:

        if existing.is_deleted:
            return "deleted"

        return "exists"

    role = Role(
        name=data.name,
        is_active=data.is_active,
        is_deleted=False,
        created_by=user_id,
        updated_by=user_id,
    )

    db.add(role)

    db.commit()

    db.refresh(role)

    return role


def get_roles(
    db: Session,
    is_active: bool = None,
    page: int | None = None,
    limit: int | None = None,
):

    query = db.query(Role)

    # =====================================================
    # HIDE DELETED ROLES
    # =====================================================

    query = query.filter(Role.is_deleted == False)

    # =====================================================
    # FILTER ACTIVE
    # =====================================================

    if is_active is not None:

        query = query.filter(Role.is_active == is_active)

    # =====================================================
    # TOTAL
    # =====================================================

    total = query.count()

    # =====================================================
    # PAGINATION
    # =====================================================

    if page and limit:

        offset = (page - 1) * limit

        roles = query.order_by(Role.created_at.desc()).offset(offset).limit(limit).all()

    else:

        roles = query.order_by(Role.created_at.desc()).all()

    return {
        "roles": roles,
        "total": total,
    }


def get_role(db: Session, role_id: int):
    return db.query(Role).filter(Role.id == role_id, Role.is_deleted == False).first()


def update_role(db: Session, role_id: int, data, updated_by: int):
    role = get_role(db, role_id)

    if not role:
        return None

    for key, value in data.dict(exclude_unset=True).items():

        setattr(role, key, value)

    role.updated_by = updated_by

    db.commit()

    db.refresh(role)

    return role


def delete_role(db: Session, role_id: int, updated_by: int):
    role = get_role(db, role_id)

    if not role:
        return None

    role.soft_delete()

    role.updated_by = updated_by

    db.commit()

    return True
