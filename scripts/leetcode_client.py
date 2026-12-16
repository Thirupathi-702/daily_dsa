"""Minimal LeetCode GraphQL client for accepted submissions."""

from __future__ import annotations

from typing import Any

import requests


class LeetCodeClient:
    GRAPHQL_URL = "https://leetcode.com/graphql"

    def __init__(
        self,
        username: str,
        session: str = "",
        csrf_token: str = "",
    ) -> None:
        self.username = username
        self.http = requests.Session()
        self.http.headers.update(
            {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131 Safari/537.36",
                "Referer": "https://leetcode.com",
                "Origin": "https://leetcode.com",
                "Content-Type": "application/json",
                "Accept": "application/json",
            }
        )
        if session:
            self.http.cookies.set("LEETCODE_SESSION", session, domain="leetcode.com", path="/")
        if csrf_token:
            self.http.headers["x-csrftoken"] = csrf_token
            self.http.headers["X-CSRFToken"] = csrf_token
            self.http.cookies.set("csrftoken", csrf_token, domain="leetcode.com", path="/")

    def _graphql(self, query: str, variables: dict[str, Any]) -> dict[str, Any]:
        response = self.http.post(
            self.GRAPHQL_URL,
            json={"query": query, "variables": variables},
            timeout=30,
        )
        try:
            response.raise_for_status()
        except requests.exceptions.HTTPError as exc:
            try:
                body = response.json()
            except requests.exceptions.JSONDecodeError:
                body = response.text[:500]
            raise RuntimeError(f"LeetCode GraphQL returned HTTP {response.status_code}: {body}") from exc

        payload = response.json()
        if payload.get("errors"):
            raise RuntimeError(payload["errors"][0].get("message", "LeetCode GraphQL error"))
        return payload["data"]

    def recent_accepted_submissions(self, limit: int = 20) -> list[dict[str, Any]]:
        query = """
        query recentAccepted($username: String!, $limit: Int!) {
          recentAcSubmissionList(username: $username, limit: $limit) {
            id
            title
            titleSlug
            statusDisplay
            lang
            timestamp
          }
        }
        """
        data = self._graphql(query, {"username": self.username, "limit": limit})
        submissions = data.get("recentAcSubmissionList") or []
        return [submission for submission in submissions if submission.get("statusDisplay") == "Accepted"]

    def question_details(self, title_slug: str) -> dict[str, Any]:
        query = """
        query questionData($titleSlug: String!) {
          question(titleSlug: $titleSlug) {
            questionFrontendId
            title
            titleSlug
            difficulty
            topicTags { name }
          }
        }
        """
        data = self._graphql(query, {"titleSlug": title_slug})
        question = data.get("question")
        if not question:
            raise RuntimeError(f"Could not find LeetCode question: {title_slug}")
        return question

    def submission_code(self, submission_id: int) -> dict[str, Any] | None:
        query = """
        query submissionDetails($submissionId: Int!) {
          submissionDetails(submissionId: $submissionId) {
            code
            runtime
            memory
            lang { name }
            timestamp
          }
        }
        """
        data = self._graphql(query, {"submissionId": submission_id})
        details = data.get("submissionDetails")
        if not details:
            raise RuntimeError(f"Could not retrieve submission {submission_id}")
        return details
