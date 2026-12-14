"""GitHub Contents API helper."""

from __future__ import annotations

import base64
from typing import Any

import requests


class GitHubClient:
    API_ROOT = "https://api.github.com"

    def __init__(self, token: str, repository: str, branch: str = "main") -> None:
        self.repository = repository
        self.branch = branch
        self.http = requests.Session()
        self.http.headers.update(
            {
                "Authorization": f"Bearer {token}",
                "Accept": "application/vnd.github+json",
                "X-GitHub-Api-Version": "2022-11-28",
                "User-Agent": "LeetCode-GitHub-Sync/1.0",
            }
        )

    def get_file(self, path: str) -> dict[str, Any] | None:
        response = self.http.get(
            f"{self.API_ROOT}/repos/{self.repository}/contents/{path}",
            params={"ref": self.branch},
            timeout=30,
        )
        if response.status_code == 404:
            return None
        response.raise_for_status()
        return response.json()

    def create_or_update_file(self, path: str, content: str, message: str) -> None:
        existing = self.get_file(path)
        payload: dict[str, Any] = {
            "message": message,
            "content": base64.b64encode(content.encode("utf-8")).decode("ascii"),
            "branch": self.branch,
        }
        if existing:
            payload["sha"] = existing["sha"]

        response = self.http.put(
            f"{self.API_ROOT}/repos/{self.repository}/contents/{path}",
            json=payload,
            timeout=30,
        )
        response.raise_for_status()
