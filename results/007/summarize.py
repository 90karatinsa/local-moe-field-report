"""Recompute the numbers in Note 007 from the files in this folder.

Run from this folder: python summarize.py. README.md lists what this does not recompute.
"""
import csv
import json
import os
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))


def p(*parts):
    return os.path.join(HERE, *parts)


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
    for s in ("Qwen4 Gyro-L run 1", "Qwen4 Gyro-L run 2", "Flash-Next Gyro-L"):
        m = {r["task"]: int(r["seconds"]) for r in runs if r["setup"] == s}
        print(f"{s}: both tasks {sum(m.values())} s = {sum(m.values()) / 60:.2f} min; share of Flash-Next's time "
              + ", ".join(f"Task {k} {100 * m[k] / fn[k]:.2f} %" for k in ("03", "10")))


def speed():
    print("\n== Measuring script runs, 15 Dec (tok/s unless noted)")
    keys = ["kisa_tok_s", "igne_prefill_tok_s", "igne_decode", "igne_dogru",
            "ajan_istem", "ajan_soguk_okuma_sn", "ajan_soguk_decode",
            "ajan_devam_okuma_sn", "ajan_devam_decode"]
    for line in open(p("speed", "measure_runs_15dec.jsonl")):
        d = json.loads(line)
        s = d["sonuc"]
        vals = {k: s[k] for k in keys if k in s}
        if vals:
            print(d["zaman"], d["model"], d["etiket"][:40], vals)


def runs_15dec():
    return [json.loads(line) for line in open(p("speed", "measure_runs_15dec.jsonl"))]


def ratios():
    print("\n== Ratios used in the note: mean of two runs, Qwen4 Gyro-L + Latin/Turkish draft vocab vs Flash-Next (afternoon)")
    rows = runs_15dec()
    q = [r["sonuc"] for r in rows if r["model"] == "qwen4-gyrol" and r["etiket"].startswith("+--mtp-draft-vocab")]
    f = [r["sonuc"] for r in rows if r["model"] == "flashnext-gyrol" and r["zaman"] >= "2026-12-15 15:00"]
    mean = lambda rs, k: sum(r[k] for r in rs) / len(rs)
    for k, what in (("kisa_tok_s", "short prompt decode"), ("ajan_soguk_decode", "agent first answer decode"),
                    ("ajan_devam_decode", "agent follow-up decode")):
        print(f"{what}: {mean(q, k):.2f} vs {mean(f, k):.2f} tok/s -> {mean(q, k) / mean(f, k):.2f}x")
    k = "ajan_soguk_okuma_sn"
    print(f"agent first read: {mean(q, k):.2f} s vs {mean(f, k):.2f} s -> {mean(f, k) / mean(q, k):.2f}x as fast")


def needle():
    print("\n== 20K needle, GSQ-RCO base vs Turkish LoRA: planted code in the answer (string match)")
    for name, test in (("base", lambda e: e == "taban"), ("lora", lambda e: e.startswith("+--lora-scaled"))):
        v = [r["sonuc"]["igne_dogru"] for r in runs_15dec()
             if r["model"] == "qwen4-gsq" and test(r["etiket"]) and "igne_dogru" in r["sonuc"]]
        print(f"{name}: {sum(v)} of {len(v)}")


def median(v):
    v = sorted(v)
    m = len(v) // 2
    return v[m] if len(v) % 2 else (v[m - 1] + v[m]) / 2


def decode_summary(name, rows, ctx_key):
    r = [x for x in rows if int(x["tokens"]) >= 200]
    v = [float(x["tok_s"]) for x in r]
    if not v:
        return
    print(f"\n== {name}: {len(rows)} requests, {len(v)} with >=200 generated tokens, "
          f"median decode {median(v):.1f} tok/s (min {min(v):.1f}, max {max(v):.1f})")
    every = [(int(x["tokens"]), float(x["tok_s"])) for x in rows if x["tok_s"]]
    print(f"   median with no floor {median([s for _, s in every]):.2f}, "
          f"with >=500 tokens {median([s for n, s in every if n >= 500]):.2f}; "
          f"generated tokens {sum(int(x['tokens']) for x in rows)}")
    for lo, hi in ((0, 40000), (40000, 70000), (70000, 130000), (130000, 10**9)):
        b = [float(x["tok_s"]) for x in r if x[ctx_key] and lo <= int(x[ctx_key]) < hi]
        if b:
            label = f"{lo // 1000}-{hi // 1000}K" if hi < 10**9 else f"{lo // 1000}K+"
            print(f"   context {label}: {len(b)} requests, median {median(b):.1f}")


def server_log():
    rows = list(csv.DictReader(open(p("speed", "coding_requests.csv"))))
    for run in ("1", "2"):
        rr = [x for x in rows if x["run"] == run]
        decode_summary(f"Qwen4 Gyro-L coding run {run} (engine console log)", rr, "prompt_total")
        gen = sum(int(x["tokens"]) / float(x["tok_s"]) for x in rr if x["tok_s"] and float(x["tok_s"]) > 0)
        busy = sum(float(x["total_s"]) for x in rr if x["total_s"])
        print(f"   engine busy {busy / 60:.1f} min (sum of whole-second request times), generating {gen / 60:.1f} min")
    fn = list(csv.DictReader(open(p("speed", "flash-next_coding_requests_13dec.csv"))))
    fr = [x for x in fn if x["task"] in ("03", "10")]
    decode_summary("Flash-Next Gyro-L coding runs, 13 Dec (engine /metrics history)", fr, "prompt_total")
    gen = sum(float(x["decode_ms"]) for x in fr if x["decode_ms"]) / 60000
    read = sum(float(x["prompt_ms"]) for x in fr if x["prompt_ms"]) / 60000
    print(f"   engine busy {gen + read:.1f} min: generating {gen:.1f}, reading prompts {read:.1f}")


def turkish():
    print("\n== Turkish, GSQ-RCO base vs Turkish LoRA (10 prompts)")
    base = json.load(open(p("turkish", "gsq_base_answers.json")))
    lora = json.load(open(p("turkish", "gsq_lora_answers.json")))
    cyr = lambda t: sum(1 for ch in t if unicodedata.name(ch, "").startswith("CYRILLIC"))
    for name, ans in (("base", base), ("lora", lora)):
        chars = sum(len(a["cevap"]) for a in ans)
        c = [(a["no"], cyr(a["cevap"])) for a in ans if cyr(a["cevap"])]
        print(f"{name}: {chars} characters, Cyrillic letters by prompt {c}, finish {[a['bitis'] for a in ans]}")
    r = list(csv.DictReader(open(p("turkish", "blind_review_mapped.csv"))))
    s = lambda k: sum(int(x[k]) for x in r)
    print("reviewer (transcribed from blind_review_tr.md with blind_key.json):",
          "mistakes base/lora", s("base_mistakes"), s("lora_mistakes"),
          "| mean Turkish", s("base_turkish") / 10, s("lora_turkish") / 10,
          "| mean content", s("base_content") / 10, s("lora_content") / 10,
          "| wins", {w: sum(1 for x in r if x["winner"] == w) for w in ("base", "lora", "tie")})


if __name__ == "__main__":
    battery()
    speed()
    ratios()
    server_log()
    turkish()
    needle()
