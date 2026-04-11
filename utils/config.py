# utils/config.py

from dataclasses import dataclass
import os
from dotenv import load_dotenv


load_dotenv()


@dataclass(frozen=True)
class TestUser:
    email: str
    password: str


@dataclass(frozen=True)
class Settings:
    base_url: str
    test_users: dict[str, TestUser]


def _get_env_var(key: str) -> str:
    value = os.getenv(key)
    if value is None or value.strip() == "":
        raise ValueError(f"Missing required environment variable: {key}")
    return value


settings: Settings = Settings(
    base_url=_get_env_var("BASE_URL"),
    test_users={
        "adopter": TestUser(
            email=_get_env_var("TEST_ADOPTER_EMAIL"),
            password=_get_env_var("TEST_ADOPTER_PASSWORD"),
        ),
        "rehomer": TestUser(
            email=_get_env_var("TEST_REHOMER_EMAIL"),
            password=_get_env_var("TEST_REHOMER_PASSWORD"),
        ),
        "type-switch": TestUser(
            email=_get_env_var("TEST_TYPE_SWITCH_USER_EMAIL"),
            password=_get_env_var("TEST_TYPE_SWITCH_USER_PASSWORD"),
        ),
    },
)
