import os
from pathlib import Path

from github import Auth, Github

from src.infrastructure.exceptions.github import NoGithubApiTokenError


def init_github_api_token(
        token_var: str | None = None,
        token_path: Path | None = None,
) -> Auth:
    """
    Initialize GitHub Auth using a token from env var or file path.

    :param token_var: Environment variable name for GitHub API token.
    :param token_path: Path to the file containing GitHub API token.
    """
    token = None

    if token_var:
        token = os.environ.get(token_var)

    if not token and token_path:
        token_path = token_path.expanduser()
        if token_path.exists():
            token = token_path.read_text().strip()

    if not token:
        raise NoGithubApiTokenError

    return Auth.Token(token)


def new_github_client(
    api_token_env_var: str | None = "GITHUB_API_TOKEN",
    api_token_path: Path | None = Path("~/.git/github_api_token"),
) -> Github:
    """
    Return GitHub client authenticated via token from env var or file.

    :param api_token_env_var: Environment variable name for GitHub API token.
    :param api_token_path: Path to the file containing GitHub API token.
    :return: Authenticated GitHub client.
    """
    auth = init_github_api_token(
        token_var=api_token_env_var,
        token_path=api_token_path,
    )
    return Github(auth=auth)
