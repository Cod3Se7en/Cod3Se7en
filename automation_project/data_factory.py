from __future__ import annotations

import random
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Iterable


@dataclass(frozen=True)
class SyntheticUser:
    user_id: str
    name: str
    email: str
    created_at: str


class DataFactory:
    """Generates deterministic synthetic data for automation runs."""

    def __init__(self, seed: int) -> None:
        self._random = random.Random(seed)

    def users(self, count: int) -> Iterable[SyntheticUser]:
        for index in range(count):
            user_id = f"USR-{self._random.randint(1000, 9999)}-{index}"
            name = self._random.choice(
                [
                    "Alex Morgan",
                    "Priya Patel",
                    "Diego Santos",
                    "Jordan Lee",
                    "Taylor Kim",
                ]
            )
            email = f"{name.lower().replace(' ', '.')}+{index}@example.com"
            created_at = datetime.now(timezone.utc).isoformat()
            yield SyntheticUser(
                user_id=user_id,
                name=name,
                email=email,
                created_at=created_at,
            )
