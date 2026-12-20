"""Keep the project links on my profile pointed at the published work."""
from pathlib import Path
import re
import unittest

README = Path(__file__).with_name("README.md")
# These are the exact URLs this page cites. A typo in a results directory
# still points to the right owner and repository but breaks the evidence link.
PROJECTS = {
    "care-call-replay", "dispatch-eta-lab", "fulfillment-policy-lab", "delayed-cue-recall",
    "hybrid-fraud-gnn", "DataScienceProject", "research-library",
    "inference-systems-lab/tree/main/results/colab-t4",
    "research-library/blob/main/REPRODUCE.md",
}
OTHER_LINKS = {
    "https://vedant1602.github.io/care-call-replay/#booking",
    "https://www.linkedin.com/in/vedant-thaker/",
    "https://doi.org/10.5281/zenodo.24375579",
}


def projects(text):
    paths = set()
    for address in re.findall(r"\]\(([^)]+)\)", text):
        if address in OTHER_LINKS:
            continue
        prefix = "https://github.com/VEDANT1602/"
        path = address.removeprefix(prefix)
        if not address.startswith(prefix) or path not in PROJECTS:
            raise ValueError(f"Review destination {address}")
        paths.add(path)
    return paths


class ProfileTests(unittest.TestCase):
    def test_project_coverage(self):
        text = README.read_text(encoding="utf8")
        self.assertEqual(projects(text), PROJECTS)
        for link in OTHER_LINKS:
            self.assertIn(f"]({link})", text)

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

    def test_personal_links_point_to_the_reviewed_destinations(self):
        for wrong in ("https://www.linkedin.com/in/different-person/",
                      "https://doi.org/10.5281/zenodo.24377777"):
            with self.subTest(link=wrong), self.assertRaises(ValueError):
                projects(f"[Link]({wrong})")

    def test_repository_name_alone_cannot_validate_a_deep_link(self):
        for path in ("inference-systems-lab/tree/main/results/nonexistent",
                     "research-library/blob/main/typo.md", "dispatch-eta-lab?unexpected=1"):
            with self.subTest(path=path), self.assertRaises(ValueError):
                projects(f"[Link](https://github.com/VEDANT1602/{path})")


if __name__ == "__main__":
    unittest.main()
