import requests
from src.infrastructure.github_client import new_github_client
from github import Repository
from urllib.parse import urlparse


class GithubApiException(Exception):
    """
    Custom exception for GitHub API.
    """
    def __init__(self, message="GitHub API error"):
        super().__init__(message)    


class GithubApi:
    def __init__(self, 
        client: new_github_client, 
        repo_name: str, 
        private: bool, 
        description: str, 
        template_url: str,
    ):
        self._client = client
        self._repo_name = repo_name
        self._private = private
        self._description = description
        self._template_url = template_url
        self._user = self._client.get_user()

    def parse_template_url(self) -> tuple[str, str]:
        parsed = urlparse(self._template_url)
        parts = parsed.path.strip("/").split("/")
        if len(parts) < 2:
            raise GithubApiException("Invalid template URL format. Expected format: https://github.com/<owner>/<repo>")
        return parts[0], parts[1]

    def create_repo(self) -> Repository.Repository:
        """
        Create a new GitHub repository.
        """
        return self._user.create_repo(
            name=self._repo_name,
            private=self._private,
            description=self._description
        )
    
    def delete_repo(self) -> None:
        """
        Delete the GitHub repository.
        """
        full_repo_name = f"{self._user.login}/{self._repo_name}"
        repo = self._client.get_repo(full_repo_name)
        repo.delete()


    def create_repo_from_template(self) -> dict:
        """
        Create a GitHub repo from a template using GitHub REST API.
        """
        template_owner, template_repo = self.parse_template_url()
        token = self._client._Github__requester._authorizationHeader.split()[1]
        url = f"https://api.github.com/repos/{template_owner}/{template_repo}/generate"

        headers = {
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github.baptiste-preview+json",
        }

        payload = {
            "owner": self._client.get_user().login,
            "name": self._repo_name,
            "private": self._private,
            "description": self._description,
            "include_all_branches": False,
        }

        response = requests.post(url, headers=headers, json=payload)

        if response.status_code == 201:
            return response.json()
        else:
            raise GithubApiException(f"Failed to create repo from template: {response.status_code} {response.text}")
