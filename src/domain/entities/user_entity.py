from dataclasses import dataclass
from datetime import datetime


@dataclass
class UserEntity:
    id: int
    username: str
    fullname: str
    age: int
    avatar_url: str | None
    created_at: datetime
    updated_at: datetime
