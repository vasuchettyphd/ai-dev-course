# scripts/test_check_course.py
import pathlib, subprocess, tempfile, unittest
from check_course import check, LESSONS, ADVANCED

REPO = pathlib.Path(__file__).resolve().parent.parent

STUB = "# Lesson\n\nStatus: coming soon\n"
RUBRIC10 = "## Rubric\n\n| Criterion | Points |\n|---|---|\n| Works | 6 |\n| Explained | 4 |\n"
RUBRIC30 = "## Rubric\n\n| Criterion | Points |\n|---|---|\n| Demo | 20 |\n| Write-up | 10 |\n"


def make_course(root):
    for w in LESSONS:
        (root / "lessons" / w).mkdir(parents=True)
        (root / "lessons" / w / "README.md").write_text(STUB)
    for a in ADVANCED:
        (root / "advanced" / a).mkdir(parents=True)
        (root / "advanced" / a / "README.md").write_text("# T\n")
    (root / "README.md").write_text("# Course\n")
    (root / ".gitattributes").write_text("*.sh text eol=lf\n")


class CheckCourse(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self.tmp.name)
        make_course(self.root)

    def tearDown(self):
        self.tmp.cleanup()

    def test_clean_course_passes(self):
        self.assertEqual(check(self.root), [])

    def test_missing_lesson_folder(self):
        (self.root / "lessons" / "05-building-with-ai" / "README.md").unlink()
        (self.root / "lessons" / "05-building-with-ai").rmdir()
        self.assertTrue(any("05-building-with-ai" in p for p in check(self.root)))

    def test_finished_lesson_needs_slides_and_assignment(self):
        (self.root / "lessons" / "01-what-is-ai" / "README.md").write_text("# Lesson 1\n")
        problems = check(self.root)
        self.assertTrue(any("slides.md" in p for p in problems))
        self.assertTrue(any("assignment.md" in p for p in problems))

    def test_rubric_must_total_10(self):
        w = self.root / "lessons" / "01-what-is-ai"
        (w / "README.md").write_text("# Lesson 1\n")
        (w / "slides.md").write_text("# s\n")
        (w / "assignment.md").write_text(RUBRIC10.replace("| 4 |", "| 3 |"))
        self.assertTrue(any("total 9" in p for p in check(self.root)))
        (w / "assignment.md").write_text(RUBRIC10)
        self.assertEqual(check(self.root), [])

    def test_lesson_14_rubric_totals_30(self):
        w = self.root / "lessons" / "14-final-demos"
        (w / "README.md").write_text("# Lesson 14\n")
        (w / "slides.md").write_text("# s\n")
        (w / "assignment.md").write_text(RUBRIC30)
        self.assertEqual(check(self.root), [])

    def test_em_dash_caught_anywhere(self):
        (self.root / "advanced" / "dbt" / "notes.py").write_text("x = 1  # a \u2014 b\n")
        self.assertTrue(any("em dash" in p for p in check(self.root)))

    def test_broken_relative_link(self):
        (self.root / "README.md").write_text("[w](lessons/99-nope/)\n[ok](lessons/01-what-is-ai/)\n[web](https://x.y)\n")
        problems = check(self.root)
        self.assertEqual(len(problems), 1)
        self.assertIn("lessons/99-nope/", problems[0])

    def test_old_numbered_tutorial_path(self):
        (self.root / "advanced" / "dbt" / "README.md").write_text("cd ai-dev-course/01-dbt\n")
        self.assertTrue(any("old path" in p for p in check(self.root)))

    def test_docs_may_mention_old_paths_and_example_links(self):
        (self.root / "docs").mkdir()
        (self.root / "docs" / "plan.md").write_text("Move `01-dbt`, see [x](lessons/99-nope/)\n")
        self.assertEqual(check(self.root), [])

    def test_shell_scripts_need_lf_rule(self):
        (self.root / ".gitattributes").write_text("")
        (self.root / "advanced" / "beads" / "run.sh").write_text("echo hi\n")
        self.assertTrue(any("eol=lf" in p for p in check(self.root)))

    def test_utf8_em_dash_in_markdown_caught(self):
        (self.root / "advanced" / "dbt" / "README.md").write_text("a \u2014 b\n", encoding="utf-8")
        self.assertTrue(any("em dash" in p for p in check(self.root)))

    def test_dot_directories_are_skipped(self):
        (self.root / ".superpowers").mkdir()
        (self.root / ".superpowers" / "x.md").write_text(
            "Move `01-dbt`, see [x](lessons/99-nope/) and a \u2014 dash\n", encoding="utf-8")
        self.assertEqual(check(self.root), [])

    def test_dot_files_are_not_skipped(self):
        (self.root / ".notes.md").write_text("a \u2014 b\n", encoding="utf-8")
        self.assertTrue(any("em dash" in p for p in check(self.root)))

    def test_notebook_em_dash_caught(self):
        (self.root / "advanced" / "dbt" / "analysis.ipynb").write_text(
            '{"cells": [{"source": "a \u2014 b"}]}\n', encoding="utf-8")
        self.assertTrue(any("em dash" in p for p in check(self.root)))

    def test_link_inside_code_fence_not_checked(self):
        (self.root / "README.md").write_text("```\n[w](lessons/99-nope/)\n```\n")
        self.assertEqual(check(self.root), [])

    def test_link_inside_inline_code_not_checked(self):
        (self.root / "README.md").write_text("Use `[w](lessons/99-nope/)` syntax.\n")
        self.assertEqual(check(self.root), [])

    def test_percent_encoded_link_resolves_to_decoded_name(self):
        (self.root / "README.md").write_text("[a](my%20file.md)\n")
        self.assertTrue(any("my file.md" in p for p in check(self.root)))
        (self.root / "my file.md").write_text("# hi\n")
        self.assertEqual(check(self.root), [])

    def test_root_relative_link_resolves_against_repo_root(self):
        (self.root / "advanced" / "dbt" / "README.md").write_text("[b](/README.md)\n")
        self.assertEqual(check(self.root), [])
        (self.root / "advanced" / "dbt" / "README.md").write_text("[b](/nope.md)\n")
        self.assertTrue(any("/nope.md" in p for p in check(self.root)))

    def test_scheme_links_are_skipped_case_insensitively(self):
        (self.root / "README.md").write_text("[c](HTTP://x.y) [m](mailto:a@b.c)\n")
        self.assertEqual(check(self.root), [])

    def test_total_row_is_ignored_in_rubric(self):
        w = self.root / "lessons" / "01-what-is-ai"
        (w / "README.md").write_text("# Lesson 1\n")
        (w / "slides.md").write_text("# s\n")
        (w / "assignment.md").write_text(RUBRIC10 + "| Total | 10 |\n")
        self.assertEqual(check(self.root), [])

    def _finished_lesson(self, assignment):
        w = self.root / "lessons" / "01-what-is-ai"
        (w / "README.md").write_text("# Lesson 1\n")
        (w / "slides.md").write_text("# s\n")
        (w / "assignment.md").write_text(assignment)

    def test_gitignored_files_are_not_scanned(self):
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
        (self.root / ".gitignore").write_text("practice/\n")
        (self.root / "practice").mkdir()
        (self.root / "practice" / "out.md").write_text("a \u2014 b\n", encoding="utf-8")
        self.assertEqual(check(self.root), [])
        (self.root / "other.md").write_text("a \u2014 b\n", encoding="utf-8")
        self.assertTrue(any("other.md" in p for p in check(self.root)))

    def test_em_dash_in_suffixless_file_caught(self):
        (self.root / "Dockerfile").write_text("# a \u2014 b\n", encoding="utf-8")
        self.assertTrue(any("Dockerfile" in p and "em dash" in p for p in check(self.root)))

    def test_binary_file_is_skipped(self):
        (self.root / "x.pdf").write_bytes(b"%PDF\xff\xfe\x80\x81 not utf8")
        self.assertEqual(check(self.root), [])

    def test_three_column_rubric_passes(self):
        self._finished_lesson("## Rubric\n\n| Criterion | What we look for | Points |\n|---|---|---|\n| A | works | 6 |\n| B | explained | 4 |\n")
        self.assertEqual(check(self.root), [])

    def test_table_outside_rubric_is_ignored(self):
        self._finished_lesson("| Day | Hours |\n|---|---|\n| Mon | 5 |\n\n" + RUBRIC10)
        self.assertEqual(check(self.root), [])

    def test_bold_total_row_is_ignored(self):
        self._finished_lesson(RUBRIC10 + "| **Total** | 10 |\n")
        self.assertEqual(check(self.root), [])

    def test_missing_rubric_heading_reported(self):
        self._finished_lesson("| Criterion | Points |\n|---|---|\n| A | 10 |\n")
        self.assertTrue(any("no ## Rubric table" in p for p in check(self.root)))



class RealRepo(unittest.TestCase):
    def test_advanced_list_matches_folders(self):
        folders = sorted(p.name for p in (REPO / "advanced").iterdir() if p.is_dir())
        self.assertEqual(folders, sorted(ADVANCED))


if __name__ == "__main__":
    unittest.main()
