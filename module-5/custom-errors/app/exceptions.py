class AppException(Exception):
    def __init__(self, detail: str, status_code: int = 400):
        self.detail = detail
        self.status_code = status_code
        super().__init__(detail)

class NotFoundError(AppException):  
    def __init__(self, resource: str = "Resource", resource_id: str = ""):
        detail = f"{resource} with ID '{resource_id}' not found."
        status_code = 404
        super().__init__(detail, status_code)

class DuplicateError(AppException):
    def __init__(self, resource: str = "Resource", resource_id: str = ""):
        detail = f"{resource} with ID '{resource_id}' already exists."
        status_code = 409
        super().__init__(detail, status_code)

class AppValidationError(AppException):
    def __init__(self, detail: str = "Validation error"):
        status_code = 422
        super().__init__(detail, status_code)