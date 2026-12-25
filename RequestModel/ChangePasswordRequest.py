from pydantic import BaseModel


class ChangePasswordRequest(BaseModel):
    CurrentPassword: str
    ConfirmPassword: str
    NewPassword: str

