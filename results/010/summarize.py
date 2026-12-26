"""Recompute the numbers in Note 010 from the files in this folder.

Run from this folder: python3 summarize.py. README.md lists what this does not recompute.
"""
import csv
import os
import statistics as st

HERE = os.path.dirname(os.path.abspath(__file__))
HY = "Hy4.1-flash IQ3_XXS"
TASKS = ("03", "10")
MIN_GEN = 40  # shorter answers are left out of the decode medians: too few tokens to time


def rows(*parts):
    with open(os.path.join(HERE, *parts)) as f:
        return list(csv.DictReader(f))


def load_requests():
    out = []
    for r in rows("speed", "requests.csv"):
        out.append({k: (v if k == "task" else float(v) if v else 0.0) for k, v in r.items()})
    return out


def groups(req):
    """Each task on its own, then both together."""
    return [(t, [r for r in req if r["task"] == t]) for t in TASKS] + [("both", req)]


def battery():
    print("== Coding battery (passed checks)")
    print("setup | task | total | direct | follow-on | minutes | failed checks")
    checks = rows("battery", "checks.csv")
    runs = rows("runs.csv")
    failed = {}
    for row in runs:
        c = [x for x in checks if x["setup"] == row["setup"] and x["task"] == row["task"]]
        ok = lambda g=None: sum(1 for x in c if x["passed"] == "1" and (g is None or x["group"] == g))
        n = lambda g=None: sum(1 for x in c if g is None or x["group"] == g)
        bad = [x["check"] for x in c if x["passed"] == "0"]
        failed[row["setup"], row["task"]] = bad
        print(f"{row['setup']} | {row['task']} | {ok()}/{n()} | {ok('direct')}/{n('direct')} | "
              f"{ok('follow-on')}/{n('follow-on')} | {row['minutes'] or '-'} | {' '.join(bad)}")
    print("both tasks: setup | passed | seconds | minutes")
    for s in dict.fromkeys(r["setup"] for r in runs):
        c = [x for x in checks if x["setup"] == s]
        sec = [int(r["seconds"]) for r in runs if r["setup"] == s and r["seconds"]]
        print(f"{s} | {sum(x['passed'] == '1' for x in c)}/{len(c)} | {sum(sec) or '-'} | "
              f"{f'{sum(sec) / 60:.1f}' if sec else '-'}")
    for t in TASKS:
        a, b = failed["starting code", t], failed[HY, t]
        print(f"Task {t}, {HY} against the starting code: {len([x for x in a if x not in b])} checks went from fail to "
              f"pass, {len([x for x in b if x not in a])} from pass to fail"
              + (f" ({' '.join(x for x in b if x not in a)})" if [x for x in b if x not in a] else ""))


def repairs():
    print("\n== Repaired copies: our edits on its code, same battery (battery/repairs.csv)")
    print("task | copy | passed | failed checks")
    v = rows("battery", "repairs.csv")
    for t, c in dict.fromkeys((r["task"], r["copy"]) for r in v):
        x = [r for r in v if (r["task"], r["copy"]) == (t, c)]
        print(f"{t} | {c} | {sum(r['passed'] == '1' for r in x)}/{len(x)} | "
              f"{' '.join(r['check'] for r in x if r['passed'] == '0') or '-'}")
    print("\n== Task 10, units that arrived (battery/arrivals.csv) and damage outside the player's building (battery/damage.csv)")
    a, d = rows("battery", "arrivals.csv"), rows("battery", "damage.csv")
    names = list(dict.fromkeys(r["code"] for r in a))
    print("check | scenario | " + " | ".join(names))
    for c, sc in dict.fromkeys((r["check"], r["scenario"]) for r in a):
        x = {r["code"]: r for r in a if (r["check"], r["scenario"]) == (c, sc)}
        print(f"{c} | {sc} | " + " | ".join(f"{x[n]['arrived']}/{x[n]['units']} by {x[n]['last_arrival_s']} s" for n in names))
    print("K12 | opened or broken in ten simulated runs | " + " | ".join(
        str(sum(int(r["doors_and_windows_opened_or_broken_outside"]) for r in d if r["code"] == n)) for n in names))
    print("\n== Its own Task 10 test on its own fix (battery/own_test_steps.csv)")
    o = rows("battery", "own_test_steps.csv")
    for step in dict.fromkeys(r["simulation_step_s"] for r in o):
        x = [r for r in o if r["simulation_step_s"] == step]
        print(f"simulation step {step} s: {sum(r['passed'] == '1' for r in x)} of {len(x)} random streams pass")


def requests(req):
    print("\n== Engine requests during the exam (speed/requests.csv)")
    print("task | requests | prompt tokens evaluated | generated tokens | longest answer | largest context at a request's end")
    for name, v in groups(req):
        print(f"{name} | {len(v)} | {sum(r['prompt_tokens_evaluated'] for r in v):.0f} | "
              f"{sum(r['generated_tokens'] for r in v):.0f} | {max(r['generated_tokens'] for r in v):.0f} | "
              f"{max(r['context_tokens_end'] for r in v):.0f}")


def decode(req):
    print(f"\n== Decode speed by context size at the end of the request (requests with >= {MIN_GEN} generated tokens)")
    print("task | context | requests | median tok/s | min | max")
    for name, v in groups(req):
        v = [r for r in v if r["generated_tokens"] >= MIN_GEN]
        for lo, hi, label in ((0, 20000, "<20K"), (20000, 40000, "20-40K"), (40000, 60000, "40-60K"),
                              (60000, 10 ** 9, ">=60K"), (0, 10 ** 9, "all")):
            x = [r["decode_tok_s"] for r in v if lo <= r["context_tokens_end"] < hi]
            if x:
                print(f"{name} | {label} | {len(x)} | {st.median(x):.1f} | {min(x):.1f} | {max(x):.1f}")
    print("task | all generated tokens / all decode seconds")
    for name, v in groups(req):
        print(f"{name} | {sum(r['generated_tokens'] for r in v) / sum(r['eval_ms'] for r in v) * 1000:.2f} tok/s")


def read(req):
    print("\n== Read speed, chunks of >= 4000 evaluated tokens")
    print("task | requests | median tok/s | min | max")
    for name, v in groups(req):
        x = [r["prompt_tok_s"] for r in v if r["prompt_tokens_evaluated"] >= 4000]
        print(f"{name} | {len(x)} | {st.median(x):.0f} | {min(x):.0f} | {max(x):.0f}")
    print("\n== Read speed by chunk size, both tasks")
    print("evaluated tokens | requests | median tok/s | median seconds | total seconds | share of all read time")
    total = sum(r["prompt_ms"] for r in req)
    for lo, hi, label in ((0, 40, "<=40"), (41, 128, "41-128"), (129, 512, "129-512"), (513, 2000, "513-2000"),
                          (2001, 10 ** 9, ">2000")):
        v = [r for r in req if lo <= r["prompt_tokens_evaluated"] <= hi]
        if v:
            ms = sum(r["prompt_ms"] for r in v)
            print(f"{label} | {len(v)} | {st.median(r['prompt_tok_s'] for r in v):.1f} | "
                  f"{st.median(r['prompt_ms'] for r in v) / 1000:.2f} | {ms / 1000:.1f} | {100 * ms / total:.1f} %")


def reread(req):
    """Prompt tokens evaluated beyond the growth of the context since the previous request of the same task."""
    summaries = {int(r["summary_request"]) for r in rows("speed", "compactions.csv")}
    n = tokens = 0
    for a, b in zip(req, req[1:]):
        growth = b["context_tokens_end"] - b["generated_tokens"] + 1 - a["context_tokens_end"]
        if a["task"] != b["task"] or int(b["request"]) in summaries or growth < -5:
            continue  # first request of a task, a summary request, or a prompt that left earlier text out
        again = min(b["prompt_tokens_evaluated"], b["prompt_tokens_evaluated"] - growth)
        if again > 5:
            n, tokens = n + 1, tokens + again
    print(f"\n== Part of the previous turn read again: {n} requests, {tokens:.0f} tokens, "
          f"{100 * tokens / sum(r['prompt_tokens_evaluated'] for r in req):.1f} % of all evaluated prompt tokens")


def drops(req):
    print("\n== Context cut back during a task (context at the end fell by more than 30 % from one request to the next)")
    print("task | request | context before | context after | tokens read again | seconds")
    v = [(a, b) for a, b in zip(req, req[1:]) if a["task"] == b["task"]
         and b["context_tokens_end"] < 0.7 * a["context_tokens_end"]]
    for a, b in v:
        print(f"{b['task']} | {b['request']:.0f} | {a['context_tokens_end']:.0f} | {b['context_tokens_end']:.0f} | "
              f"{b['prompt_tokens_evaluated']:.0f} | {b['prompt_ms'] / 1000:.1f}")
    ms = sum(b["prompt_ms"] for _, b in v)
    print(f"together {ms / 1000:.0f} s, {100 * ms / sum(r['prompt_ms'] for r in req):.1f} % of all read time")


def compactions(req):
    print("\n== Context compactions (speed/compactions.csv)")
    print("task | request | tokens before, client's count | after | client seconds | summary tokens | writing s | reading s")
    by = {int(r["request"]): r for r in req}
    v, write = rows("speed", "compactions.csv"), 0
    for r in v:
        q = by[int(r["summary_request"])]
        write += q["eval_ms"] / 1000
        print(f"{r['task']} | {r['summary_request']} | {r['client_tokens_before']} | {r['client_tokens_after']} | "
              f"{r['client_seconds']} | {r['summary_tokens']} | {q['eval_ms'] / 1000:.1f} | {q['prompt_ms'] / 1000:.1f}")
    sec = sum(float(r["client_seconds"]) for r in v)
    after = sum(float(r["next_prompt_s"]) for r in v)
    wall_s = sum(float(r["end_s"]) - float(r["start_s"]) for r in rows("speed", "windows.csv"))
    tok = sum(int(r["summary_tokens"]) for r in v)
    print(f"together {sec:.0f} s, {100 * sec / wall_s:.1f} % of the session time; writing the summaries {write:.0f} s, "
          f"{tok} tokens, {100 * tok / sum(r['generated_tokens'] for r in req):.1f} % of all generated tokens; "
          f"with the first read after each one ({after:.0f} s) {100 * (sec + after) / wall_s:.1f} %")


def draft(req):
    print("\n== Draft tokens")
    print("task | requests with drafts | generated | accepted | acceptance | accepted drafts as share of generated tokens")
    for name, v in groups(req):
        g, a = sum(r["draft_generated"] for r in v), sum(r["draft_accepted"] for r in v)
        print(f"{name} | {sum(r['draft_generated'] > 0 for r in v)}/{len(v)} | {g:.0f} | {a:.0f} | {a / g:.3f} | "
              f"{100 * a / sum(r['generated_tokens'] for r in v):.1f} %")
    summ = {int(r["summary_request"]) for r in rows("speed", "compactions.csv")}
    for label, v in (("the five context summaries", [r for r in req if int(r["request"]) in summ]),
                     ("all other requests", [r for r in req if int(r["request"]) not in summ])):
        a, n = sum(r["draft_accepted"] for r in v), sum(r["generated_tokens"] for r in v)
        print(f"{label}: {a:.0f} accepted draft tokens of {n:.0f} generated, {100 * a / n:.1f} %")


def wall(req):
    print("\n== Where the wall time went")
    print("window | seconds | reading | writing | outside the engine")
    w = {r["task"]: (float(r["start_s"]), float(r["end_s"])) for r in rows("speed", "windows.csv")}
    size = {t: w[t][1] - w[t][0] for t in TASKS}
    size["both"] = sum(size.values())
    line = lambda name, s, a, b: print(f"{name} | {s:.0f} | {a:.0f} s ({100 * a / s:.1f} %) | "
                                       f"{b:.0f} s ({100 * b / s:.1f} %) | {s - a - b:.0f} s ({100 * (s - a - b) / s:.1f} %)")
    for name, v in groups(req):
        a, b = sum(r["prompt_ms"] for r in v) / 1000, sum(r["eval_ms"] for r in v) / 1000
        line(f"Task {name}" if name != "both" else "both tasks", size[name], a, b)
    line("exam start to end, with the scoring between the tasks", w["10"][1] - w["03"][0], a, b)
    print("generated tokens per second of session time: " + ", ".join(
        f"{name} {sum(r['generated_tokens'] for r in v) / size[name]:.1f}" for name, v in groups(req)))


def hardware():
    print("\n== GPUs (speed/gpu.csv): mean / max")
    print("gpu | task | samples | power W | use % | memory MiB (max) | clock MHz | temperature C")
    g = rows("speed", "gpu.csv")
    for gpu, label in (("1", "RTX 3090"), ("0", "RTX 4060 Laptop")):
        for t in TASKS + ("both",):
            v = [r for r in g if r["gpu"] == gpu and (r["task"] == t or t == "both" and r["task"])]
            c = lambda k: [float(r[k]) for r in v]
            mm = lambda k, d=0: f"{st.mean(c(k)):.{d}f} / {max(c(k)):.{d}f}"
            print(f"{label} | {t} | {len(v)} | {mm('power_w')} | {mm('utilization_pct')} | "
                  f"{max(c('memory_used_mib')):.0f} | {mm('clock_mhz')} | {mm('temperature_c')}")
    print("\n== Temperatures (speed/temperature.csv): mean / max")
    t = rows("speed", "temperature.csv")
    print(f"first sample {t[0]['seconds']} s after the exam's start")
    keys = [k for k in t[0] if k not in ("seconds", "task")]
    print("task | samples | " + " | ".join(keys))
    for name in TASKS + ("both",):
        v = [r for r in t if r["task"] == name or name == "both" and r["task"]]
        print(f"{name} | {len(v)} | " + " | ".join(
            f"{st.mean(x):.0f} / {max(x):.0f}" if x else "-"
            for x in ([float(r[k]) for r in v if r[k]] for k in keys)))


def sweep():
    print("\n== Settings sweep, short prompts (speed/sweep.csv): 250 tokens each for code, a story and copying a file")
    print("start | threads | lookup | cpu share | cache MiB | n-gram max | code tok/s | story | copy | "
          "all three: 750 tokens / total time | cache hits % | uploaded MiB | note")
    v = rows("speed", "sweep.csv")
    ms = lambda r: [float(r[k]) for k in ("code_ms", "story_ms", "copy_ms")]
    for r in v:
        cache = r["cache_mib_3090"] + (f" + {r['cache_mib_4060']}" if r["cache_mib_4060"] else "")
        print(f"{r['server_start']} | {r['threads']} | {r['cache_lookup']} | {r['cpu_share']} | {cache} | {r['ngram_n_max']} | "
              + " | ".join(f"{250000 / x:.1f}" for x in ms(r)) + f" | {750000 / sum(ms(r)):.1f} | "
              f"{r['decode_cache_hit_pct'] or '-'} | {r['decode_uploaded_mib'] or '-'} | {r['note']}")
    a = {r["server_start"]: r for r in v}
    # Share 0.90: same cache size, but only the host run had drafting on. Share 0.80: both with drafting, but the
    # graph run had the larger cache. No draft was accepted in these two prompts.
    for share, g, h in (("0.90", a["3"], a["15"]), ("0.80", a["12"], a["14"])):
        print(f"host against graph lookup at 18 threads, share {share}, code and story: "
              + ", ".join(f"{100 * (x / y - 1):+.1f} %" for x, y in list(zip(ms(g), ms(h)))[:2]))


def context():
    print("\n== One 48,897-token prompt, then follow-ups; and small appends to a growing chat (speed/context.csv)")
    print("test | step | threads | lookup | new prompt tokens | read s | read tok/s | generated | decode tok/s")
    for r in rows("speed", "context.csv"):
        print(" | ".join(r.values()))


if __name__ == "__main__":
    battery()
    repairs()
    r = load_requests()
    requests(r)
    decode(r)
    read(r)
    reread(r)
    drops(r)
    compactions(r)
    draft(r)
    wall(r)
    hardware()
    sweep()
    context()
