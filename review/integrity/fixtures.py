"""Local design fixtures. A version label alone does not establish approval."""
from pathlib import Path
import json
import os
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
UPSTREAM = Path(os.environ.get("EJJ_INTENT_ROOT", "/tmp/ejj-reference/source")).resolve()
SKILL = UPSTREAM / "src/skills/ejj-intent-recovery"
PIN = "ae81143adcc08cc6c4d2c0593c2fe85ae66f7463"
EXAMPLES = ROOT / "docs/design/examples"
FILES = {
    "rev1": EXAMPLES / "01-omitted-duty.json",
    "rev2": ROOT / "review/information/rev2.json",
    "rev3": EXAMPLES / "02-reviewed-result.json",
    "ask": EXAMPLES / "03-open-scope.json",
}


def fixture(name, version="0.2"):
    """Generate a synthetic test candidate, never migrate a real decision."""
    case = json.loads(FILES[name].read_text())
    case["schemaVersion"] = version
    return case


def check_pin():
    def git(*args):
        return subprocess.check_output(["git", "-C", UPSTREAM, *args], text=True).strip()
    if git("rev-parse", "HEAD") != PIN or git("status", "--porcelain", "--", "src/skills/ejj-intent-recovery"):
        raise RuntimeError("Expected a clean upstream skill at " + PIN)
