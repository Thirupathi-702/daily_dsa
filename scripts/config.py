"""Environment configuration for the LeetCode sync scripts."""

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    leetcode_username: str
    github_token: str
    github_repository: str
    github_branch: str = "main"
    leetcode_session: str = ""
    leetcode_csrf_token: str = ""
    submission_limit: int = 20

    @classmethod
    def from_env(cls) -> "Settings":
        username = os.getenv("LEETCODE_USERNAME", "").strip()
        github_token = os.getenv("GITHUB_TOKEN", "").strip()
        repository = os.getenv("GITHUB_REPOSITORY", "").strip()

        if not username:
            raise RuntimeError("LEETCODE_USERNAME is required")
        if not github_token:
            raise RuntimeError("GITHUB_TOKEN is required")
        if not repository:
            raise RuntimeError("GITHUB_REPOSITORY is required")

        try:
            submission_limit = int(os.getenv("LEETCODE_SUBMISSION_LIMIT", "20"))
        except ValueError as exc:
            raise RuntimeError("LEETCODE_SUBMISSION_LIMIT must be an integer") from exc

        return cls(
            leetcode_username=username,
            github_token=github_token,
            github_repository=repository,
            github_branch=os.getenv("GITHUB_BRANCH", "main").strip() or "main",
            leetcode_session=os.getenv("LEETCODE_SESSION", "").strip(),
            leetcode_csrf_token=os.getenv("LEETCODE_CSRFTOKEN", "").strip(),
            submission_limit=submission_limit,
        )
