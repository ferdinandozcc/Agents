"""The secret scanner. Every key below is assembled at run time, so this file holds none."""
import importlib.util
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("secret_scan", ROOT / "tools" / "secret_scan.py")
assert spec and spec.loader
S = importlib.util.module_from_spec(spec)
sys.modules["secret_scan"] = S
spec.loader.exec_module(S)

BODY = "Qx7Lm2Vt9Kp4Rz8Nc3Wd6Hs1Jf5Gb0Ya"          # 32 mixed characters, nobody's key
KEYS = {
    "Anthropic API key": "sk-" + "ant-api03-" + BODY,
    "OpenAI-style API key": "sk-" + "proj-" + BODY + BODY[:8],
    "GitHub token": "gh" + "p_" + BODY + "Zq4T",
    "AWS access key id": "AK" + "IA" + "Q7LM2VT9KP4RZ8NC",
    "Google API key": "AI" + "za" + BODY + "x1Z",
    "Slack token": "xo" + "xb-" + "1234567890-" + BODY[:16],
    "private key": "-----BEGIN " + "RSA PRIVATE KEY-----",
    "key or token assigned in a file": "MISTRAL_API_KEY=" + BODY,
}


@pytest.mark.parametrize("kind", sorted(KEYS))
def test_each_kind_of_key_is_found_wherever_it_sits(kind, tmp_path):
    for n, text in enumerate((KEYS[kind], f'client = Client(api_key="{KEYS[kind]}")', f"notes\n\n> pasted from chat: {KEYS[kind]}\n",
                              f'{{"event": "tool", "input": {{"header": "{KEYS[kind]}"}}}}')):
        file = tmp_path / f"f{n}.txt"
        file.write_text(text)
        hits = S.scan([file])
        assert len(hits) == 1 and hits[0][0] == file, (kind, text)
    assert S.findings(KEYS[kind])[0][1] == kind or kind == "OpenAI-style API key"      # the Anthropic rule is tried first


def test_the_report_never_prints_the_key(tmp_path, capsys):
    file = tmp_path / "config.py"
    file.write_text(f"ok = 1\nKEY = '{KEYS['Anthropic API key']}'\n")
    assert S.main([str(file)]) == 1
    out = capsys.readouterr()
    assert "config.py:2: Anthropic API key" in out.err and BODY not in out.err + out.out and "Rotate" in out.err


@pytest.mark.parametrize("harmless", [
    "ANTHROPIC_API_KEY=your-key-here",
    'os.environ.setdefault("ANTHROPIC_API_KEY", "test-key")',
    "ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}",
    "api_key = os.environ['ANTHROPIC_API_KEY']",
    "TOKEN=aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
    "MAX_TOKENS=4096 and AGENT_MAX_TOKENS: 8192",
    "sha256 b47f63e34f6ee4c0e1a1ed3d5b5bd4a7c0d2d2f4a0d2f4c1d6a0c3d0d4a0e3a1",
    "the task-id is sk-short",
    "password: <ask the person>",
    "SECRET_NAME = MISTRAL_API_KEY",
])
def test_placeholders_and_names_are_not_keys(harmless):
    assert S.findings(harmless) == []


# answers: watch
def test_the_repository_holds_no_key_or_token():
    hits = S.scan(S.tracked())
    assert hits == [], [(str(p.relative_to(ROOT)), n, kind) for p, n, kind in hits]


def test_the_example_file_lists_every_setting_the_code_reads_and_no_real_value():
    import re
    example = (ROOT / ".env.example").read_text()
    assert S.findings(example) == []
    read = set()
    for folder in ("shared", "mcp_server", "operations/tender_pipeline", "product/release_pipeline", "product/weekly_synthesis"):
        for f in (ROOT / folder).rglob("*.py"):
            read |= set(re.findall(r'"((?:AGENT|ANTHROPIC)_[A-Z_]+)"', f.read_text()))
    tuning = {"AGENT_PRICE_IN", "AGENT_PRICE_OUT", "AGENT_CACHE_READ_FACTOR", "AGENT_CACHE_WRITE_FACTOR", "AGENT_MAX_RETRIES",
              "AGENT_TIMEOUT_S", "AGENT_MAX_HOLDS", "AGENT_APPROVAL_TTL_S", "AGENT_SWITCH", "AGENTS_MCP_EXPOSE"}
    assert {name for name in read - tuning if name not in example} == set()
    assert not (ROOT / ".env").exists() or ".env\n" in (ROOT / ".gitignore").read_text()
