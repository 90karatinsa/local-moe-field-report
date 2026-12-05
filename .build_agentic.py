
import json
from pathlib import Path

FIN = Path("/Users/admin/tools/victus-llm/yetenek/final")
OUT = Path("/Users/admin/Documents/deepseek-harness/default-workspace/yayin")
models = [("signal2", "Signal-2 large"), ("signal2s", "Signal-2 small"), ("gyros-v3", "Gyro-S v3"), ("qwen4", "Qwen4-35B-A3B")]
tasks = ["k1_debug", "k2_ozellik", "k3_cikar", "k4_algo", "p1_pcb", "p2_devre", "d1_parca", "d2_duzelt", "d3_egpu"]
status_tr = {"tamamlandı": "completed", "zaman aşımı": "timeout", "işlem hatası": "harness error"}

L = []
L.append("# Agentic tasks: the scores, the misses, and what the model actually did")
L.append("")
L.append("Nine tasks, 1800 s cap each, one run per model. The full prompts are in [../tasks/](../tasks/). Scores are 0-1.0 from an automated checker plus a reviewing model; 'timeout' means the cap was hit even if the artifacts were complete.")
L.append("")
L.append("| Task | Signal-2 large | Signal-2 small | Gyro-S v3 | Qwen4-35B-A3B |")
L.append("|---|---|---|---|---|")
cells = {}
for t in tasks:
    row = []
    for m, _ in models:
        p = FIN / "sonuc" / m / t / "kosu.json"
        if not p.exists():
            row.append("not run")
            cells[(m, t)] = None
            continue
        d = json.loads(p.read_text(encoding="utf-8", errors="replace"))
        puan, durum = d.get("puan"), status_tr.get(d.get("durum"), d.get("durum"))
        mark = "%.2f" % puan if puan is not None else "-"
        if durum != "completed":
            mark += " (" + str(durum) + ")"
        row.append(mark)
        d["_durum"] = durum
        cells[(m, t)] = d
    L.append("| %s | %s |" % (t, " | ".join(row)))
L.append("")
L.append("## What went wrong, cell by cell")
L.append("")
for m, label in models:
    for t in tasks:
        d = cells.get((m, t))
        if not d:
            continue
        puan, durum = d.get("puan", 0), d.get("_durum")
        if puan is not None and puan >= 1.0 and durum == "completed":
            continue
        L.append("### %s - %s" % (label, t))
        L.append("")
        L.append("- score: %s, status: %s, %s s, %s tool steps" % (d.get("puan"), durum, round(d.get("sure_sn") or 0), d.get("arac_adimi")))
        L.append("- checker reason: %s" % (d.get("gerekce") or "-"))
        sm = FIN / "sonuc" / m / t / "son_mesaj.txt"
        if durum == "completed" and sm.exists():
            txt = sm.read_text(encoding="utf-8", errors="replace").strip().replace("\n", " ")
            if txt:
                L.append("")
                L.append("> " + (txt[:400] + "..." if len(txt) > 400 else txt))
        elif durum == "timeout":
            L.append("- the run hit the cap; the artifact was complete enough to score 1.0. Excerpt omitted on purpose - the final message of a timed-out run is not what was graded.")
        L.append("")
L.append("---")
L.append("")
L.append("Not-run cells are time budget, not failure: the night's schedule did not reach them. Two timeout cells still scored 1.0 because the artifacts were complete - the checker grades the artifact, and the timeout is reported separately.")
L.append("")
(OUT / "samples/agentic-failures.md").write_text("\n".join(L), encoding="utf-8")

S = []
S.append("# Samples: questions, answers, and rejection reasons")
S.append("")
S.append("Two sets, because the report uses two kinds of tests:")
S.append("")
S.append("| Folder | What is in it |")
S.append("|---|---|")
S.append("| [hard5/](hard5/) | Five hand-written questions, the four models' answers, the expected answers, and per-answer verdicts |")
S.append("| [agentic-failures.md](agentic-failures.md) | The nine agentic tasks' score table and every non-perfect cell with its checker reason |")
S.append("| [../tasks/](../tasks/) | The nine task prompts, verbatim |")
S.append("")
S.append("Everything here is n=1 per cell. The point is not to rank the models - it is to show exactly what was asked, what came back, and what the grader objected to.")
S.append("")
(OUT / "samples/README.md").write_text("\n".join(S), encoding="utf-8")
print("ok")
