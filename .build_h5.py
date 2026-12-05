
import re, shutil
from pathlib import Path

SRC = Path("/Users/admin/tools/victus-llm")
OUT = Path("/Users/admin/Documents/deepseek-harness/default-workspace/yayin")
Z5 = SRC / "yetenek/zor5"
models = ["signal2", "signal2s", "gyros-v3", "qwen4"]
labels = {"signal2": "Signal-2 large", "signal2s": "Signal-2 small", "gyros-v3": "Gyro-S v3", "qwen4": "Qwen4-35B-A3B"}

exp = OUT / "samples/hard5/expected"
exp.mkdir(parents=True, exist_ok=True)
for i in range(1, 6):
    shutil.copy(Z5 / ("s%d_cevap.txt" % i), exp / ("s%d.md" % i))

def last_cevap(path, want_last=True):
    if not path.exists():
        return None
    txt = path.read_text(encoding="utf-8", errors="replace").strip()
    if not txt:
        return "(empty)"
    for line in reversed(txt.splitlines()):
        m = re.match(r"\s*CEVAP:\s*(.+)", line)
        if m:
            return m.group(1).strip()
    return "(no CEVAP line)"

expected = {}
for i in range(1, 6):
    expected[i] = last_cevap(Z5 / ("s%d_cevap.txt" % i))

# S1 is code, graded by tests: verdicts from the official run table
s1_verdict = {
    "signal2": ("PASS", ""),
    "signal2s": ("FAIL", "the code raised IndexError when the harness ran it"),
    "gyros-v3": ("FAIL", "the code did not pass the tests"),
    "qwen4": ("FAIL", "empty answer: 32K thinking budget exhausted"),
}

verdict = {1: s1_verdict}
for i in range(2, 6):
    row = {}
    for m in models:
        got = last_cevap(Z5 / ("sonuc_%s" % m) / ("s%d.txt" % i))
        if got is None or got.startswith("("):
            row[m] = ("FAIL", "empty answer: 32K thinking budget exhausted")
        elif got.strip() == expected[i].strip():
            row[m] = ("PASS", "")
        else:
            g = got if len(got) < 60 else got[:57] + "..."
            e = expected[i] if len(expected[i]) < 40 else expected[i][:37] + "..."
            row[m] = ("FAIL", "answered %s, expected %s" % (g, e))
    verdict[i] = row

qtitles = {1: "S1 - reservation strips (algorithm)", 2: "S2 - necklace / colour ring", 3: "S3 - Hamming decoder", 4: "S4 - workshop schedule", 5: "S5 - Turkish accounting/office question"}

L = []
L.append("# Hard-5: the questions, the answers, and why each was rejected")
L.append("")
L.append("Five hand-written questions, 32K thinking budget, one run per model. The answer format is a final line starting with CEVAP:. S1 is code and is graded by running it against tests; S2-S5 are graded against a fixed expected answer.")
L.append("")
L.append("Full question texts: [s1_question.md](s1_question.md) ... [s5_question.md](s5_question.md). Full model answers: [answers/](answers/). Expected answers: [expected/](expected/).")
L.append("")
L.append("| Model | S1 | S2 | S3 | S4 | S5 | Score |")
L.append("|---|---|---|---|---|---|---:|")
for m in models:
    cells = ["PASS" if verdict[i][m][0] == "PASS" else "FAIL" for i in range(1, 6)]
    score = sum(1 for i in range(1, 6) if verdict[i][m][0] == "PASS")
    L.append("| %s | %s | %d/5 |" % (labels[m], " | ".join(cells), score))
L.append("")
for i in range(1, 6):
    L.append("## " + qtitles[i])
    L.append("")
    L.append("Question: [s%d_question.md](s%d_question.md) - expected: [expected/s%d.md](expected/s%d.md)" % (i, i, i, i))
    L.append("")
    L.append("| Model | Final answer | Verdict | Why |")
    L.append("|---|---|---|---|")
    for m in models:
        got = last_cevap(Z5 / ("sonuc_%s" % m) / ("s%d.txt" % i))
        if got and len(got) > 160:
            got = got[:157] + "..."
        got = (got or "(no file)").replace("|", "\\|")
        v, why = verdict[i][m]
        L.append("| %s | %s | %s | %s |" % (labels[m], got, v, why or "-"))
    L.append("")
L.append("---")
L.append("")
L.append("Notes: the four models here are the ones in the report. Other builds (Gyro-L, Rana, DeepSeek) were run on the same exam; their numbers are in the run note. S3 is a 16-bit Hamming decoder with a permuted bit order and a mask - all four models got the schema right and the table wrong.")
L.append("")
(OUT / "samples/hard5/README.md").write_text("\n".join(L), encoding="utf-8")
print("expected last lines:", {i: expected[i][:30] for i in expected})
print("scores:", {m: sum(1 for i in range(1,6) if verdict[i][m][0]=="PASS") for m in models})
