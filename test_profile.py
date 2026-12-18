"""Keep the project links on my profile pointed at the published work."""
from pathlib import Path
import re
import unittest
from urllib.parse import urlsplit

README = Path(__file__).with_name("README.md")
PROJECTS = {"dispatch-eta-lab", "fulfillment-policy-lab", "delayed-cue-recall",
            "inference-systems-lab", "hybrid-fraud-gnn", "DataScienceProject",
            "research-library", "care-call-replay"}


def projects(text):
    paths = set()
    for address in re.findall(r"\]\(([^)]+)\)", text):
        if address == "https://vedant1602.github.io/care-call-replay/#booking":
            continue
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

    def test_booking_demo(self):
        live = "https://vedant1602.github.io/care-call-replay/#booking"
        self.assertIn(f"]({live})", README.read_text(encoding="utf8"))
        self.assertEqual(projects(f"[Try the booking demo]({live})"), set())

    def test_other_pages_or_fragments_are_rejected(self):
        for ending in ("unrelated/#booking", "care-call-replay/#missing",
                       "care-call-replay/?redirect=unknown#booking"):
            with self.subTest(path=ending), self.assertRaises(ValueError):
                projects(f"[Demo](https://vedant1602.github.io/{ending})")

    def test_changed_owner_or_host(self):
        for bad in ("https://github.com/unrelated/repo", "https://github.com.example/owner/project"):
            with self.assertRaises(ValueError):
                projects(f"[Project]({bad})")


if __name__ == "__main__":
    unittest.main()
