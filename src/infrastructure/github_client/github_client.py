import os
from pathlib import Path
from typing import Optional
from github import Auth, Github


class NoGithubApiToken(Exception):
    """
    Custom exception for missing GitHub API token
    """
    def __init__(self, message="GitHub API token not found"):
        super().__init__(message)


def init_github_api_token(
    token_var: Optional[str] = None,
    token_path: Optional[Path] = None,
) -> Auth:
    """
    Initialize GitHub Auth using a token from env var or file path.
    """
    token = None

    # Try from environment variable
    if token_var:
        token = os.environ.get(token_var)

    # Try from token path
    if not token and token_path:
        token_path = token_path.expanduser()
        if token_path.exists():
            token = token_path.read_text().strip()

    # Raise error if token still not found
    if not token:
        raise NoGithubApiToken

    return Auth.Token(token)


def new_github_client(
    api_token_env_var: Optional[str] = "GITHUB_API_TOKEN",
    api_token_path: Optional[Path] = Path("~/.git/github_api_token"),
) -> Github:
    """
    Return GitHub client authenticated via token from env var or file.
    """
    auth = init_github_api_token(
        token_var=api_token_env_var,
        token_path=api_token_path,
    )
    return Github(auth=auth)
