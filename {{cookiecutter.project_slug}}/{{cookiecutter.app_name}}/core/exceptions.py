from fastapi import HTTPException, status


class BaseAppException(Exception):
    """Base exception class for application-specific exceptions"""

    def __init__(self, message: str = "An error occurred"):
        self.message = message
        super().__init__(self.message)


class ValidationError(BaseAppException):
    """Raised when validation fails"""

    pass


class NotFoundError(BaseAppException):
    """Raised when a resource is not found"""

    pass


class DuplicateError(BaseAppException):
    """Raised when trying to create a duplicate resource"""

    pass


class AuthenticationError(BaseAppException):
    """Raised when authentication fails"""

    pass


class AuthorizationError(BaseAppException):
    """Raised when authorization fails"""

    pass


# HTTP Exception helpers
def not_found_exception(detail: str = "Resource not found") -> HTTPException:
    """Create a 404 HTTP exception"""
    return HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=detail)


def bad_request_exception(detail: str = "Bad request") -> HTTPException:
    """Create a 400 HTTP exception"""
    return HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=detail)


def unauthorized_exception(detail: str = "Unauthorized") -> HTTPException:
    """Create a 401 HTTP exception"""
    return HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail=detail,
        headers={"WWW-Authenticate": "Bearer"},
    )


def forbidden_exception(detail: str = "Forbidden") -> HTTPException:
    """Create a 403 HTTP exception"""
    return HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=detail)


def conflict_exception(detail: str = "Resource already exists") -> HTTPException:
    """Create a 409 HTTP exception"""
    return HTTPException(status_code=status.HTTP_409_CONFLICT, detail=detail)
