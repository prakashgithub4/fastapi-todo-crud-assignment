from typing import Annotated

from fastapi import APIRouter, Depends, status, HTTPException
from ResponseModel.UserResponse import UserResponse
from ResponseModel.LoginResponse import LoginResponse
from RequestModel.UserRequest import UserRequest
from database.db import sessionDependency
from CommonResponse import CommonResponse
from models.User import User
from sqlmodel import select
from fastapi.security import OAuth2PasswordRequestForm
from bcrypt import gensalt, hashpw
from utility.common import athorizeCredencials, create_token
from utility.auth import authenticateUser 

router = APIRouter(
    prefix="/auth",
    tags=["Auth"]
)


@router.post(
    '/signup',
    status_code=status.HTTP_201_CREATED,
    response_model=CommonResponse[UserResponse],
)
async def createUser(userReq: UserRequest, session: sessionDependency):
    existingEmail = session.exec(
        select(User).where(User.email == userReq.email)
    ).first()
    if existingEmail:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Email already exsists",
        )

    user = User.model_validate(userReq)
    user.password = (
        hashpw(user.password.encode("utf-8"), gensalt()).decode("utf-8")
    )
    session.add(user)
    session.commit()
    session.refresh(user)

    return CommonResponse(
            success=True,
            message="User Signup Successfully",
            data=user,
        )


@router.post(
    "/login",
    status_code=status.HTTP_200_OK,
    response_model=CommonResponse[LoginResponse],
)
async def signIn(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
    session: sessionDependency,
):
    email = form_data.username
    password = form_data.password
    db_user = athorizeCredencials(email, password, session)
    if not db_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credential",
        )
    
    accessToken = create_token({
        "sub": str(db_user.id)
    })
    return CommonResponse(
        success=True,
        message="User Logged In Successfully",
        data={
            "id": db_user.id,
            "email": db_user.email,
            "access_token": accessToken,
            "token_type": "bearer",
        },
    )


@router.get('/profile', response_model=CommonResponse[UserResponse])
def get_profile(
    currentUser: Annotated[str, Depends(authenticateUser)],
    session: sessionDependency,
):
    getUser = select(User).where(User.id == int(currentUser))

    response = session.exec(getUser).first()

    return CommonResponse(
        success=True,
        message="User Profile Retrieved Successfully",
        data=response,
    )