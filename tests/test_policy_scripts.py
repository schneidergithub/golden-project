from pathlib import Path
import importlib.util
import sys
import unittest
import yaml

ROOT = Path(__file__).resolve().parents[1]


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


wsjf = load_module("calculate_wsjf", ROOT / "scripts/ci/calculate_wsjf.py")
risk_module = load_module("classify_risk", ROOT / "scripts/ci/classify_risk.py")
project_bootstrap = load_module("bootstrap_project", ROOT / "scripts/project/bootstrap_project.py")


class WsjfTests(unittest.TestCase):
    def test_calculation(self):
        self.assertEqual(wsjf.calculate(8, 5, 7, 4), 5.0)

    def test_bounds(self):
        with self.assertRaises(ValueError):
            wsjf.calculate(11, 5, 7, 4)


class RiskTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.policy = yaml.safe_load((ROOT / ".github/policies/risk-rules.yml").read_text())

    def test_normal_documentation_change_is_low(self):
        result = risk_module.classify(["docs/guide.md"], 20, self.policy)
        self.assertEqual(result.level, "low")

    def test_workflow_change_is_high(self):
        result = risk_module.classify([".github/workflows/build.yml"], 20, self.policy)
        self.assertEqual(result.level, "high")

    def test_workflow_plus_large_change_is_critical(self):
        result = risk_module.classify([".github/workflows/build.yml"], 1500, self.policy)
        self.assertEqual(result.level, "critical")


class ProjectBootstrapTests(unittest.TestCase):
    def test_single_select_field_input(self):
        payload = project_bootstrap.field_input(
            "PVT_test",
            {"name": "Risk", "type": "single_select", "options": ["Low", "High"]},
            "2026-07-27",
        )
        self.assertEqual(payload["dataType"], "SINGLE_SELECT")
        self.assertEqual(len(payload["singleSelectOptions"]), 2)

    def test_iteration_field_input(self):
        payload = project_bootstrap.field_input(
            "PVT_test",
            {"name": "Iteration", "type": "iteration", "duration_days": 14},
            "2026-07-27",
        )
        self.assertEqual(payload["iterationConfiguration"]["duration"], 14)


if __name__ == "__main__":
    unittest.main()
