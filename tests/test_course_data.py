from datetime import date
from pathlib import Path
import tempfile
import unittest

from scripts.course_data import (
    evaluation_badges,
    rating_average,
    registration_links,
    total_participants,
)
from scripts.session_overview import event_title, session_status

COURSE_YML = """\
offerings:
  - institution: Example University
    platform: Example LMS
    registration_url: https://lms.example.org/course/1
    status: {status}
semesters:
  - id: 2
    name: WiSe 2023/24
    participants: 3
    evaluation_average: 4.3
  - id: 1
    name: SuSe 2023
    participants: 14
    evaluation_average: 4.4
"""


def write_course(root: Path, status: str) -> None:
    (root / "course.yml").write_text(COURSE_YML.format(status=status), encoding="utf-8")


class SessionOverviewLocalChangesTest(unittest.TestCase):
    def test_free_text_date_is_upcoming(self):
        self.assertEqual(session_status({"date": "On demand"}, date(2027, 1, 2))[0], "⚪ Upcoming")

    def test_explicit_event_title_takes_precedence(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            (root / "docs").mkdir()
            (root / "docs" / "week.qmd").write_text("---\ntitle: Page title\n---\n", encoding="utf-8")
            event = {
                "type": "session",
                "title": "Week 3: Introduction to Python (II)",
                "materials": [{"type": "details", "path": "docs/week.html"}],
            }
            self.assertTrue(event_title(event, root).startswith("[Week 3: Introduction to Python (II)](docs/week.html)"))
            del event["title"]
            self.assertTrue(event_title(event, root).startswith("[Page title](docs/week.html)"))


class CourseDataTest(unittest.TestCase):
    def test_rating_average_truncates_to_one_decimal(self):
        items = [{"evaluation_average": v} for v in ("4.9", "4.9", "4.3", "4.4")]
        self.assertEqual(rating_average(items), 4.6)
        self.assertEqual(total_participants([{"participants": 5}, {"participants": "12"}]), 17)

    def test_badges_use_course_yml(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            write_course(root, "archived")
            badges = evaluation_badges(root)
        self.assertIn("Rating-★★★★★%20(4.3%20/%205)", badges)
        self.assertIn("Enrollment-17%20students", badges)

    def test_registration_only_for_active_offerings(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            write_course(root, "archived")
            self.assertEqual(registration_links(root), "")
            write_course(root, "active")
            self.assertIn("(https://lms.example.org/course/1)", registration_links(root))
            self.assertIn("*Example LMS* platform", registration_links(root))


if __name__ == "__main__":
    unittest.main()
