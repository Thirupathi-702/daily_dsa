"""Sync recent accepted LeetCode submissions into markdown files."""

from __future__ import annotations

import re

from .config import Settings
from .github_client import GitHubClient
from .leetcode_client import LeetCodeClient


def safe_filename(title: str, question_id: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    return f"{question_id.zfill(4)}-{slug}.py"


def difficulty_folder(difficulty: str) -> str:
    return difficulty.lower().capitalize() if difficulty else "Easy"


def main() -> None:
    settings = Settings.from_env()
    leetcode = LeetCodeClient(
        settings.leetcode_username,
        settings.leetcode_session,
        settings.leetcode_csrf_token,
    )
    github = GitHubClient(
        settings.github_token,
        settings.github_repository,
        settings.github_branch,
    )

    submissions = leetcode.recent_accepted_submissions(settings.submission_limit)
    synced = 0

    for submission in submissions:
        submission_id = int(submission["id"])
        title_slug = submission["titleSlug"]
        question = leetcode.question_details(title_slug)

        try:
            details = leetcode.submission_code(submission_id)
        except RuntimeError as exc:
            print(f"Skipping submission {submission_id}: {exc}")
            continue

        language = details.get("lang") if details else None
        if isinstance(language, dict):
            language = language.get("name")
        if language != "python3":
            continue

        question_id = str(question["questionFrontendId"])
        difficulty = difficulty_folder(question["difficulty"])
        filename = safe_filename(question["title"], question_id)
        path = f"Python/{difficulty}/{filename}"

        topics = ", ".join(tag["name"] for tag in question.get("topicTags") or [])
        header = (
            "# " + question["title"] + "\n\n"
            f'- Problem: https://leetcode.com/problems/{title_slug}/\n'
            f"- Difficulty: {difficulty}\n"
            f"- Submission: https://leetcode.com/submissions/detail/{submission_id}/\n"
        )
        if topics:
            header += f"- Topics: {topics}\n"
        header += "\n```python\n"

        code = details["code"].rstrip() + "\n"
        markdown = header + code + "```\n"

        github.create_or_update_file(
            path,
            markdown,
            f"Sync LeetCode {question_id}: {question['title']}",
        )
        synced += 1

    print(f"Synced {synced} Python submission(s).")


if __name__ == "__main__":
    main()
