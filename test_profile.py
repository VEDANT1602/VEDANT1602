"""Keep the project links on my profile pointed at the published work."""
from pathlib import Path
import re
import unittest
from urllib.parse import urlsplit

README = Path(__file__).with_name("README.md")
PROJECTS = {"dispatch-eta-lab", "fulfillment-policy-lab", "delayed-cue-recall",
            "inference-systems-lab", "hybrid-fraud-gnn", "DataScienceProject",
            "research-library"}


def projects(text):
    paths = set()
    for address in re.findall(r"\]\(([^)]+)\)", text):
        url = urlsplit(address)
        if url.scheme != "https" or url.netloc not in {"github.com", "www.linkedin.com", "doi.org"}:
            raise ValueError(f"Review destination {address}")
        if url.netloc == "github.com":
            owner, name, *_ = url.path.strip("/").split("/")
            if owner != "VEDANT1602":
                raise ValueError(f"Unexpected project owner {owner}")
            paths.add(name)
    return paths


class ProfileTests(unittest.TestCase):
    def test_project_coverage(self):
        self.assertEqual(projects(README.read_text(encoding="utf8")), PROJECTS)

    def test_changed_owner_or_host(self):
        for bad in ("https://github.com/unrelated/repo", "https://github.com.example/owner/project"):
            with self.assertRaises(ValueError):
                projects(f"[Project]({bad})")


if __name__ == "__main__":
    unittest.main()
