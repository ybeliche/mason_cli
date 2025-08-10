from dataclasses import dataclass, field
from urllib.parse import urlparse

import requests
from github import Repository

from src.infrastructure.exceptions.github import GithubApiError
from src.infrastructure.github_client.github_client import new_github_client


@dataclass
class GithubApi:
    client: new_github_client
    repo_name: str
    private: bool
    description: str
    template_url: str
    _user: any = field(init=False)

    MIN_TEMPLATE_PARTS: int = 2
    HTTP_CREATED: int = 201

    def __post_init__(self):
        self._user = self.client.get_user()

    def parse_template_url(self) -> tuple[str, str]:
        """
        Parse the template URL to extract the owner and repository name.

        :return: A tuple containing the owner and repository name.
        :raises GithubApiError: If the template URL is invalid or does not contain enough parts.
        """
        parsed = urlparse(self.template_url)
        parts = parsed.path.strip("/").split("/")
        if len(parts) < self.MIN_TEMPLATE_PARTS:
            raise GithubApiError("Invalid template URL format. Expected format: https://github.com/<owner>/<repo>")
        return parts[0], parts[1]

    def create_repo(self) -> Repository.Repository:
        """
        Create a new GitHub repository.

        :return: The created repository object.
        """
        return self._user.create_repo(
            name=self.repo_name,
            private=self.private,
            description=self.description
        )

    def delete_repo(self) -> None:
        """
        Delete the GitHub repository.

        :return None: This method does not return anything.
        """
        full_repo_name = f"{self._user.login}/{self.repo_name}"
        repo = self.client.get_repo(full_repo_name)
        repo.delete()

    def create_repo_from_template(self) -> dict:
        """
        Create a GitHub repo from a template using GitHub REST API.

        :return: JSON response from the GitHub API containing the created repository details.
        :raises GithubApiException: If the API request fails or returns an error.
        """
        template_owner, template_repo = self.parse_template_url()
        token = self.client._Github__requester._authorizationHeader.split()[1]
        url = f"https://api.github.com/repos/{template_owner}/{template_repo}/generate"

        headers = {
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github.baptiste-preview+json",
        }

        payload = {
            "owner": self.client.get_user().login,
            "name": self.repo_name,
            "private": self.private,
            "description": self.description,
            "include_all_branches": False,
        }

        response = requests.post(
            url,
            headers=headers,
            json=payload,
            timeout=10,
            allow_redirects=True,
        )

        if response.status_code == self.HTTP_CREATED:
            return response.json()
        else:
            raise GithubApiError(f"Failed to create repo from template: {response.status_code} {response.text}")
