import json
from pathlib import Path
import sys
import tempfile
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from privacy_audit import scan, to_markdown

class PrivacyScannerTests(unittest.TestCase):
    def test_detects_without_printing_literal(self):
        secret="synthetic-test-secret-value"
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)
            (p/"app.ts").write_text(f'const password = "{secret}";\nlocalStorage.setItem("student_profile", data);\n',encoding="utf-8")
            (p/"db.sql").write_text("ALTER TABLE clients DISABLE ROW LEVEL SECURITY;\n",encoding="utf-8")
            (p/"export.csv").write_text("fictional,record\n",encoding="utf-8")
            result=scan(p)
            ids={x["rule"] for x in result["findings"]}
            self.assertTrue({"SECRET_LITERAL","LOCAL_SENSITIVE_STORAGE","RLS_DISABLED","DATA_ARTIFACT"} <= ids)
            self.assertNotIn(secret,json.dumps(result))
            self.assertNotIn(secret,to_markdown(result))
            self.assertNotIn("fictional,record",to_markdown(result))
    def test_clean_fixture_not_certified(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)
            (p/"app.ts").write_text('const color = "blue";\n',encoding="utf-8")
            self.assertEqual(scan(p)["findings"],[])
            self.assertIn("does not establish compliance",to_markdown(scan(p)))
    def test_does_not_read_env_or_dependencies_or_links(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp); (p/"node_modules").mkdir()
            (p/"node_modules"/"secret.js").write_text('const password = "synthetic-secret-value";')
            (p/".env").write_text("SECRET_KEY=synthetic-unsafe-value")
            (p/"symlink.js").symlink_to(p/"node_modules"/"secret.js")
            out=scan(p)
            self.assertEqual({x["rule"] for x in out["findings"]},{"ENV_FILE"})
            self.assertNotIn("synthetic",json.dumps(out))
    def test_safe_paths_and_limits(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)
            (p/"demo@example.test.csv").write_text("test")
            (p/"z.csv").write_text("test")
            result=scan(p,max_files=1)
            self.assertTrue(result["scope"]["limit_reached"])
            self.assertNotIn("demo@example.test",json.dumps(result))
    def test_candidates_do_not_claim_compliance(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)
            (p/"privacy.md").write_text("draft")
            (p/"policy.sql").write_text("ALTER TABLE profiles ENABLE ROW LEVEL SECURITY;")
            result=scan(p)
            self.assertTrue(result["candidate_signals"]["privacy_notice_candidate"])
            self.assertTrue(result["candidate_signals"]["rls_candidate"])
            self.assertEqual(result["findings"],[])
if __name__=="__main__":
    unittest.main()
