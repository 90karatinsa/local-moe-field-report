"""Recompute the numbers in Note 008 from the files in this folder.

Run from this folder: python3 summarize.py. README.md lists what this does not recompute.
"""
import csv
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))


def p(*parts):
    return os.path.join(HERE, *parts)


# Routed-expert (MoE) blocks of the 40-block stack, counted from the GGUF tensor names.
MOE_BLOCKS = [3, 4, 5, 7, 8, 9, 10, 12, 13, 14, 15, 17, 18, 19, 20, 22, 23, 24, 25,
              27, 28, 29, 30, 32, 33, 34, 36, 37]


def battery():
    print("== Coding battery (passed checks)")
    print("setup | task | total | direct | follow-on | minutes | failed checks")
    checks = list(csv.DictReader(open(p("battery", "checks.csv"))))
    for row in csv.DictReader(open(p("runs.csv"))):
        c = [x for x in checks if x["setup"] == row["setup"] and x["task"] == row["task"]]
        ok = lambda g=None: sum(1 for x in c if x["passed"] == "1" and (g is None or x["group"] == g))
        n = lambda g=None: sum(1 for x in c if g is None or x["group"] == g)
        failed = " ".join(x["check"] for x in c if x["passed"] == "0")
        print(f"{row['setup']} | {row['task']} | {ok()}/{n()} | {ok('direct')}/{n('direct')} | "
              f"{ok('follow-on')}/{n('follow-on')} | {row['minutes'] or '-'} | {failed}")
    runs = list(csv.DictReader(open(p("runs.csv"))))
    fn = {r["task"]: int(r["seconds"]) for r in runs if r["setup"] == "Flash-Next Gyro-L"}
    for s in ("Mistral 5 Nano run 1", "Mistral 5 Nano run 2"):
        m = {r["task"]: int(r["seconds"]) for r in runs if r["setup"] == s}
        print(f"{s}: both tasks {sum(m.values())} s = {sum(m.values()) / 60:.2f} min; share of Flash-Next's time "
              + ", ".join(f"Task {k} {100 * m[k] / fn[k]:.2f} %" for k in ("03", "10")))


def speed_bench():
    print("\n== llama-bench -fa 1 -p 512 -n 64 -r 1 (single repeat), one RTX 3090")
    print("n_cpu_moe | moe blocks on cpu | expert layers on gpu | pp512 | tg64")
    for r in csv.DictReader(open(p("speed", "bench_ncmoe.csv"))):
        n = int(r["n_cpu_moe"])
        on_cpu = sum(1 for b in MOE_BLOCKS if b < n)
        print(f"{n} | {on_cpu} | {len(MOE_BLOCKS) - on_cpu} | {r['pp512_tps']} | {r['tg64_tps']}")


def speed_uzun():
    print("\n== Server request measurements (uzun_sonuc.jsonl): one prompt, 128 generated tokens (2,165-token prompt)")
    print("tag | chars | prompt_tokens | pp_tps | tg_tps | seconds | watts avg/max | vram_max_MiB")
    for line in open(p("speed", "uzun_sonuc.jsonl")):
        d = json.loads(line)
        ex = d.get("ornek") or {}
        print(f"{d['etiket']} | {d['karakter']} | {d['prompt_token']} | {d['pp_tps']:.1f} | {d['tg_token']} tok at "
              f"{d['tg_tps']:.2f} | {d['sure_s']} | {ex.get('watt_ort')}/{ex.get('watt_max')} | {ex.get('vram_max_MiB')}")


def tune():
    print("\n== moe-cache-tune.py (tune.log, 18 Dec 13:27-13:37)")
    txt = open(p("speed", "tune.log")).read()
    for line in txt.splitlines():
        if re.match(r"^\d/6 ", line) or line.startswith("recommended") or "cache up to" in line:
            print(line.strip())


def tool_sessions():
    print("\n== Two agent sessions on one 29-test Python task (tool_sessions.json)")
    for s in json.load(open(p("speed", "tool_sessions.json"))):
        print(f"{s['settings']}: {s['elapsed_s']} s, {s['requests']} requests ({s['requests_200']} HTTP 200), "
              f"{s['structured_tool_calls']} tool calls, {s['malformed_tool_call_responses']} malformed, "
              f"tests {s['tests_run'] - s['tests_failed']}/{s['tests_run']} pass, decode median "
              f"{s['decode_median_tok_s']} tok/s (quarters {s['decode_quarter_min_tok_s']}-{s['decode_quarter_max_tok_s']})")


def template():
    print("\n== Chat template and tool calls (arac_dusunce.jsonl)")
    for line in open(p("speed", "arac_dusunce.jsonl")):
        d = json.loads(line)
        u = d.get("usage") or {}
        tc = d.get("tool_calls")
        m = re.search(r"'name': '([^']+)'", str(tc))
        name = m.group(1) if m else "-"

        print(f"{d['etiket']} | {d['test']} | HTTP {d['durum']} | finish {d['finish']} | completion "
              f"{u.get('completion_tokens')} | reasoning_content {d['reasoning_content_uzunluk']} chars | "
              f"content {len(d['content'] or '')} chars | tool_calls {name} | error {(d.get('hata') or '-')[:70]}")


if __name__ == "__main__":
    battery()
    speed_bench()
    speed_uzun()
    tune()
    tool_sessions()
    template()
