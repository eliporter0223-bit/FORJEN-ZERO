from security.passwords import hash_password, verify_password


def test_password_security():
    password = "ForjenZero_Test123!"

    hashed_password = hash_password(password)

    print("Password hashed successfully.")

    assert hashed_password != password

    assert verify_password(password, hashed_password) is True

    assert verify_password("WrongPassword123!", hashed_password) is False

    print("Correct password verification: PASSED")
    print("Incorrect password rejection: PASSED")
    print("\nFORJEN ZERO password security tests passed!")


if __name__ == "__main__":
    test_password_security()