from math import ceil


def success_response(
    data=None,
    message="Success",
    pagination=None,
):
    return {
        "success": True,
        "message": message,
        "data": data,
        "pagination": pagination,
    }


def error_response(
    message="Error",
    errors=None,
):
    return {
        "success": False,
        "message": message,
        "errors": errors or [],
    }


def pagination_response(
    data,
    total,
    page,
    limit,
    message="Success",
):
    total_pages = ceil(total / limit) if limit else 1

    return {
        "success": True,
        "message": message,
        "data": data,
        "pagination": {
            "page": page,
            "limit": limit,
            "total": total,
            "total_pages": total_pages,
        },
    }