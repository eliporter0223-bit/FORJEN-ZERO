from pydantic import ValidationError

from backend.schemas.auth import UserRegistration


def test_user_registration():

    user = UserRegistration(
        email="test@forjenzero.com",
        full_name="Test User",
        password="ForjenZero_Test123!"
    )

    assert user.email == "test@forjenzero.com"
    assert user.full_name == "Test User"

    print("Valid registration: PASSED")

    try:
        UserRegistration(
            email="not-an-email",
            full_name="Test User",
            password="ForjenZero_Test123!"
        )
        raise AssertionError("Invalid email was accepted.")

    except ValidationError:
        print("Invalid email rejection: PASSED")

    try:
        UserRegistration(
            email="test@forjenzero.com",
            full_name="Test User",
            password="short"
        )
        raise AssertionError("Short password was accepted.")

    except ValidationError:
        print("Short password rejection: PASSED")

    print("\nFORJEN ZERO registration schema tests passed!")


if __name__ == "__main__":
    test_user_registration()