from sqlalchemy.orm import Session

from app.models.user import User

from app.repositories.user_repository import UserRepository

from app.services.auth.password_service import (
    hash_password,
    verify_password
)

from app.services.auth.jwt_service import (
    create_access_token
)


class AuthService:

    @staticmethod
    def register(
        db: Session,
        name: str,
        email: str,
        password: str
    ):

        existing = UserRepository.get_by_email(
            db,
            email
        )

        if existing:
            raise Exception(
                "Email already exists"
            )

        user = User(
            name=name,
            email=email,
            password_hash=hash_password(
                password
            )
        )

        user = UserRepository.create(
            db,
            user
        )

        return user

    @staticmethod
    def login(
        db: Session,
        email: str,
        password: str
    ):

        user = UserRepository.get_by_email(
            db,
            email
        )

        if not user:
            raise Exception(
                "Invalid credentials"
            )

        if not verify_password(
            password,
            user.password_hash
        ):
            raise Exception(
                "Invalid credentials"
            )

        token = create_access_token(
            user.id
        )

        return token