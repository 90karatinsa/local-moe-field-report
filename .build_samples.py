
import json, re, shutil
from pathlib import Path

SRC = Path("/Users/admin/tools/victus-llm")
OUT = Path("/Users/admin/Documents/deepseek-harness/default-workspace/yayin")
Z5 = SRC / "yetenek/zor5"
FIN = SRC / "yetenek/final"

models = ["signal2", "signal2s", "gyros-v3", "qwen4"]
labels = {"signal2": "Signal-2 large", "signal2s": "Signal-2 small", "gyros-v3": "Gyro-S v3", "qwen4": "Qwen4-35B-A3B"}

# 1. hard-5 prompts + answers
h5 = OUT / "samples/hard5"
(h5 / "answers").mkdir(parents=True, exist_ok=True)
for i in range(1, 6):
    shutil.copy(Z5 / "sabit_istem" / f"s{i}_istem.md", h5 / f"s{i}_question.md")
for m in models:
    d = h5 / "answers" / m
    d.mkdir(parents=True, exist_ok=True)
    for i in range(1, 6):
        p = Z5 / f"sonuc_{m}" / f"s{i}.txt"
        if p.exists():
            shutil.copy(p, d / f"s{i}.txt")

def last_cevap(text):
    for line in reversed(text.strip().splitlines()):
        mm = re.match(r"\s*CEVAP:\s*(.+)", line)
        if mm:
            return mm.group(1).strip()
    return None

expected = {}
for i in range(1, 6):
    expected[i] = (Z5 / f"s{i}_cevap.txt").read_text(encoding="utf-8", errors="replace").strip()

rows = []
for i in range(1, 6):
    for m in models:
        p = Z5 / f"sonuc_{m}" / f"s{i}.txt"
        txt = p.read_text(encoding="utf-8", errors="replace") if p.exists() else ""
        got = last_cevap(txt) if txt.strip() else None
        rows.append((i, m, got, len(txt)))

print("expected:")
for i in range(1, 6):
    print(" S%d: %s" % (i, expected[i][:80].replace("\n", " ")))
print("answers:")
for i, m, got, n in rows:
    print(" S%d %-9s %4dB got=%s" % (i, m, n, (got or "(empty)")[:70]))

# copy task prompts
tasks = OUT / "tasks"
tasks.mkdir(exist_ok=True)
task_ids = ["k1_debug", "k2_ozellik", "k3_cikar", "k4_algo", "p1_pcb", "p2_devre", "d1_parca", "d2_duzelt", "d3_egpu"]
for t in task_ids:
    p = FIN / t / "gorev.md"
    if p.exists():
        shutil.copy(p, tasks / f"{t}.md")

# collect agentic failures
fails = []
for m in models:
    base = FIN / "sonuc" / m
    if not base.exists():
        continue
    for t in task_ids:
        kp = base / t / "kosu.json"
        if not kp.exists():
            fails.append((m, t, None, "not run", ""))
            continue
        d = json.loads(kp.read_text(encoding="utf-8", errors="replace"))
        if d.get("puan", 1.0) < 1.0 or d.get("durum") != "tamamlandı":
            sm = base / t / "son_mesaj.txt"
            excerpt = sm.read_text(encoding="utf-8", errors="replace")[:600] if sm.exists() else ""
            fails.append((m, t, d.get("puan"), d.get("durum"), excerpt))

print("agentic non-perfect cells:", len(fails))
for f in fails[:14]:
    print(" ", f[0], f[1], f[2], f[3])
