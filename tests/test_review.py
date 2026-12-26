import json, sys, tempfile, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import review as L

FINDING = ('### {id}\n- finding: The limit is untested.\n- type: unsupported\n- impact: high\n'
           '- evidence: {ev}\n- check: Time it.\n- question: Wait for the test?\n')
REFEREE = ('### F1\n- merges: {ids}\n- headline: The limit is untested.\n- verdict: stands\n- impact: high\n'
           '- why: One small test.\n- check: Time it.\n- question: Wait?\n')


class Case(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        d = Path(self.tmp.name)
        (d / "src").mkdir()
        (d / "goal.md").write_text("Be back within 15 minutes.")
        (d / "plan.md").write_text("Three reports confirm **six minutes**.")
        (d / "src/a.md").write_text("The test took 6 minutes. It held no orders.")
        (d / "src/b.md").write_text("The test came in at six minutes. Cover ends at 14:00.")
        (d / "src/c.md").write_text("Confirmed at six minutes.")
        self.d, self.run_dir = d, d / "run"
        L.start(self.run_dir, d / "goal.md", d / "plan.md", d / "src")

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, stage, **files):
        for name in L.REVIEWERS:
            text = files.get(name.replace("-", "_"), "No findings.\nNo replies.\n")
            (self.run_dir / stage / f"{name}.md").write_text(text)

    def finish(self, ids):
        L.merge(self.run_dir)
        (self.run_dir / "referee.md").write_text(REFEREE.format(ids=ids))
        return L.report(self.run_dir)

    TRACES = ('### TRACE 1\n- evidence: S2 | "came in at six minutes"\n- from: S1 | "took 6 minutes"\n'
              '### TRACE 2\n- evidence: S3 | "Confirmed at six minutes"\n- from: S2 | "came in at six minutes"\n')

    def test_each_reviewer_gets_only_its_own_view(self):
        packs = self.run_dir / "packs"
        self.assertFalse((packs / "assumptions/sources").exists())
        self.assertFalse((packs / "devils-advocate/draft.md").exists())
        self.assertTrue((packs / "source-check/sources").exists())

    def test_three_documents_from_one_test_count_once(self):
        self.write("round-1",
                   source_check=FINDING.format(id="SC-1", ev='S1 | "took 6 minutes"') + self.TRACES,
                   premortem=FINDING.format(id="PM-1", ev='S2 | "The test came in at six minutes."'),
                   devils_advocate=FINDING.format(id="DA-1", ev='S3 | "Confirmed at six minutes."'))
        L.open_shared(self.run_dir)
        self.write("round-2")
        f = self.finish("SC-1, PM-1, DA-1")["findings"][0]
        self.assertEqual(len(f["raised_separately_by"]), 3)
        self.assertEqual(f["documents_cited"], ["S1", "S2", "S3"])
        self.assertEqual(f["independent_sources"], ["S1"])

    def test_other_passages_in_a_copying_document_still_count(self):
        self.write("round-1", source_check=FINDING.format(
            id="SC-1", ev='S1 | "took 6 minutes"\n- evidence: S2 | "Cover ends at 14:00"') + self.TRACES)
        L.open_shared(self.run_dir)
        self.write("round-2")
        self.assertEqual(self.finish("SC-1")["findings"][0]["independent_sources"], ["S1", "S2"])

    def test_draft_is_not_evidence_for_itself(self):
        self.write("round-1", assumptions=FINDING.format(id="AS-1", ev='D | "confirm six minutes"'))
        L.open_shared(self.run_dir)
        self.write("round-2")
        self.assertEqual(self.finish("AS-1")["findings"][0]["independent_sources"], [])

    def test_invented_quote_is_refused(self):
        self.write("round-1", source_check=FINDING.format(id="SC-1", ev='S1 | "took 9 minutes"'))
        with self.assertRaisesRegex(L.ReviewError, "not in S1"):
            L.open_shared(self.run_dir)

    def test_missing_reviewer_stops_the_run(self):
        self.write("round-1")
        (self.run_dir / "round-1/premortem.md").unlink()
        with self.assertRaisesRegex(L.ReviewError, "missing"):
            L.open_shared(self.run_dir)

    def test_round_1_cannot_change_after_sealing(self):
        self.write("round-1", source_check=FINDING.format(id="SC-1", ev='S1 | "took 6 minutes"'))
        L.open_shared(self.run_dir)
        self.write("round-2")
        (self.run_dir / "round-1/source-check.md").write_text("No findings.")
        with self.assertRaisesRegex(L.ReviewError, "changed after it was sealed"):
            L.merge(self.run_dir)

    def test_agreeing_without_evidence_is_refused(self):
        self.write("round-1", source_check=FINDING.format(id="SC-1", ev='S1 | "took 6 minutes"'))
        L.open_shared(self.run_dir)
        self.write("round-2", premortem="### PM-R1\n- on: SC-1\n- move: support\n- reason: I agree.\n")
        with self.assertRaisesRegex(L.ReviewError, "needs evidence"):
            L.merge(self.run_dir)

    def test_referee_cannot_drop_a_finding(self):
        self.write("round-1", source_check=FINDING.format(id="SC-1", ev='S1 | "took 6 minutes"')
                   + FINDING.format(id="SC-2", ev='S1 | "held no orders"'))
        L.open_shared(self.run_dir)
        self.write("round-2")
        with self.assertRaisesRegex(L.ReviewError, "SC-2 was left out"):
            self.finish("SC-1")

    def test_too_many_findings_are_refused(self):
        self.write("round-1", source_check="".join(
            FINDING.format(id=f"SC-{i}", ev='S1 | "took 6 minutes"') for i in range(1, 8)))
        with self.assertRaisesRegex(L.ReviewError, "Keep the 6"):
            L.open_shared(self.run_dir)

    def test_one_agent_runs_say_so(self):
        run = self.d / "solo"
        L.start(run, self.d / "goal.md", self.d / "plan.md", self.d / "src", mode="one-agent")
        self.run_dir = run
        self.write("round-1", source_check=FINDING.format(id="SC-1", ev='S1 | "took 6 minutes"'))
        L.open_shared(run)
        self.write("round-2")
        self.finish("SC-1")
        self.assertIn("not independent", (run / "REPORT.md").read_text())

    def test_circular_citations_are_one_source(self):
        docs = {"S1": "alpha beta", "S2": "gamma delta"}
        a, b = {"doc": "S1", "quote": "alpha beta"}, {"doc": "S2", "quote": "gamma delta"}
        traces = [{"doc": "S1", "span": (0, 10), "from_doc": "S2", "from_span": (0, 11)},
                  {"doc": "S2", "span": (0, 11), "from_doc": "S1", "from_span": (0, 10)}]
        self.assertEqual(L.count_sources([a, b], docs, traces)[1], ["S1"])


class Example(unittest.TestCase):
    def test_published_example_reproduces(self):
        import shutil
        src = ROOT / "examples/orders-database/run"
        with tempfile.TemporaryDirectory() as t:
            run = Path(t) / "run"
            shutil.copytree(src, run)
            before = (run / "report.json").read_text("utf-8"), (run / "REPORT.md").read_text("utf-8")
            L.report(run)
            self.assertEqual(before, ((run / "report.json").read_text("utf-8"), (run / "REPORT.md").read_text("utf-8")))
            self.assertEqual(json.loads(before[0])["status"], "pending_human_decision")


if __name__ == "__main__":
    unittest.main()
