from dataclasses import dataclass
from enum import Enum

from src.domain.entities.base import BaseEntity


class Visibility(Enum):
    PUBLIC = "public"
    PRIVATE = "private"


@dataclass(eq=False)
class Repository(BaseEntity):
    name: str
    template_url: str
    visibility: Visibility = Visibility.PUBLIC
    description: str | None = None

    def __post_init__(self):
        if not self.name:
            raise ValueError("Repository name cannot be empty")
        if not self.template_url:
            raise ValueError("Template URL cannot be empty")

    def get_oid(self) -> str:
        return self.oid


@dataclass(eq=False)
class RepositoryCreationResult(BaseEntity):
    success: bool
    repository_url: str | None = None
    error_message: str | None = None

    def get_oid(self) -> str:
        return self.oid

