from sqlalchemy.orm import Session
from sqlalchemy import or_
from app.models.user import User
from app.core.security import hash_password, verify_password


def authenticate_user(db: Session, email: str, password: str):
    user = (
        db.query(User)
        .filter(User.email == email.lower(), User.is_deleted == False)
        .first()
    )

    if not user:
        return None

    if not user.is_active:
        return None

    if not verify_password(password, user.password):
        return None

    return user


def create_user(db: Session, data, user_id: int | None):
    email = data.email.lower()

    existing = db.query(User).filter(User.email == email).first()

    if existing:
        if existing.is_deleted:
            return "deleted"

        return "exists"

    user = User(
        first_name=data.first_name,
        last_name=data.last_name,
        email=email,
        password=hash_password(data.password),
        mobile_number=data.mobile_number,
        job_title=data.job_title,
        work_location=data.work_location,
        role_id=data.role_id,
        department_id=data.department_id,
        is_active=True,
        created_by=user_id,
        updated_by=user_id,
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user


def get_users(
    db: Session,
    search: str = None,
    is_active: bool = None,
    page: int | None = None,
    limit: int | None = None,
):

    query = db.query(User)

    # =====================================================
    # HIDE DELETED USERS
    # =====================================================

    query = query.filter(User.is_deleted == False)

    # =====================================================
    # SEARCH
    # =====================================================

    if search:

        query = query.filter(
            or_(
                User.first_name.ilike(f"%{search}%"),
                User.last_name.ilike(f"%{search}%"),
                User.email.ilike(f"%{search}%"),
            )
        )

    # =====================================================
    # FILTERS
    # =====================================================

    if is_active is not None:

        query = query.filter(User.is_active == is_active)

    # =====================================================
    # TOTAL
    # =====================================================

    total = query.count()

    # =====================================================
    # PAGINATION
    # =====================================================

    if page and limit:

        offset = (page - 1) * limit

        users = query.order_by(User.created_at.desc()).offset(offset).limit(limit).all()

    else:

        users = query.order_by(User.created_at.desc()).all()

    return {
        "users": users,
        "total": total,
    }

def get_user_list(
    db: Session,
    is_active: bool | None = None,
):
    query = db.query(
        User.id,
        User.email,
    )

    query = query.filter(
        User.is_deleted == False
    )

    if is_active is not None:
        query = query.filter(
            User.is_active == is_active
        )

    users = (
        query.order_by(User.email.asc())
        .all()
    )

    return [
        {
            "id": user.id,
            "email": user.email,
        }
        for user in users
    ]

def get_user(db: Session, user_id: int):
    return db.query(User).filter(User.id == user_id, User.is_deleted == False).first()


def update_user(db: Session, user_id: int, data, updated_by: int):
    user = get_user(db, user_id)

    if not user:
        return None

    for key, value in data.dict(exclude_unset=True).items():

        if key == "email":
            continue

        if key == "password":
            value = hash_password(value)

        setattr(user, key, value)

    user.updated_by = updated_by

    db.commit()
    db.refresh(user)

    return user


def delete_user(db: Session, user_id: int, updated_by: int):
    user = get_user(db, user_id)

    if not user:
        return None

    user.soft_delete()
    user.updated_by = updated_by

    db.commit()

    return True
