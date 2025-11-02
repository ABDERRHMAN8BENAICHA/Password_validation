import pytest
from src.password_validation import password_validation


@pytest.mark.parametrize(
    "password,expected",
    [
        (
            "",
            {
                "is_valid": False,
                "errors": "Password must be at least 8 characters\n"
                          "The password must contain at least 2 numbers\n"
                          "password must contain at least one capital letter\n"
                          "password must contain at least one special character\n"
            },
        ),
        (
            "aqswdefrgt",
            {
                "is_valid": False,
                "errors": "The password must contain at least 2 numbers\n"
                          "password must contain at least one capital letter\n"
                          "password must contain at least one special character\n"
            },
        ),
        (
            "aqswdef32rgt",
            {
                "is_valid": False,
                "errors": "password must contain at least one capital letter\n"
                          "password must contain at least one special character\n"
            },
        ),
        (
            "aqSwdef32rgt",
            {
                "is_valid": False,
                "errors": "password must contain at least one special character\n"
            },
        ),
        (
            "1asDfgh1+",
            {
                "is_valid": True,
                "errors": ""
            },
        ),
    ],
)
def test_password_validation(password, expected):
    assert password_validation(password) == expected
