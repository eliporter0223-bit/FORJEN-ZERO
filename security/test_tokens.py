from datetime import timedelta

import jwt

from backend.config import settings
from security.tokens import create_access_token, decode_access_token


def test_jwt_tokens():

    user_id = "test-user-001"

    token = create_access_token(user_id)

    decoded = decode_access_token(token)

    assert decoded["sub"] == user_id
    assert "iat" in decoded
    assert "exp" in decoded

    print("JWT creation: PASSED")
    print("JWT decoding: PASSED")

    try:
        decode_access_token(token + "invalid")
        raise AssertionError("Invalid token was accepted.")

    except jwt.InvalidTokenError:
        print("Invalid token rejection: PASSED")

    expired_token = create_access_token(
        user_id,
        expires_delta=timedelta(seconds=-1)
    )

    try:
        decode_access_token(expired_token)
        raise AssertionError("Expired token was accepted.")

    except jwt.ExpiredSignatureError:
        print("Expired token rejection: PASSED")

    print("\nFORJEN ZERO JWT tests passed!")


if __name__ == "__main__":
    test_jwt_tokens()