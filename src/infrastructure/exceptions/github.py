from dataclasses import dataclass

from src.infrastructure.exceptions.base import InfrastructureError


@dataclass(eq=False)
class GithubApiError(InfrastructureError):
    message: str = "GitHub API error"


@dataclass(eq=False)
class NoGithubApiTokenError(Exception):
    message: str = "GitHub API token not found"
