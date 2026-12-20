"""Turn the Strata terminal server's console log into one CSV row per finished request.

Usage: python parse_engine_log.py <server.log> <out.csv>

The log has no timestamps. Requests are cut at each "done:" line. Run 1 and run 2 are told
apart by the one request that ended with finish reason "length": the 5-token warm-up request
we sent between the two runs. The first finished request was a manual "2+2?" check and is
labelled "check".
"""
import csv
import re
import statistics
import sys

READ = re.compile(r"reading the prompt: ([\d,]+) of ([\d,]+) tokens, ([\d.]+) s so far")
DONE = re.compile(r"done: (\d+) tokens in ([\d.]+) s \(([\d.]+) tok/s\) \((\w+), cancel=(\w+)\)")
TOOL = re.compile(r"writing a tool call: (\w+):")
LIMIT = re.compile(r"thinking limited to (\d+) of max_tokens (\d+)")


def num(s):
    return int(s.replace(",", ""))


def main(src, dst):
    rows, cur = [], {}
    run = "check"
    for line in open(src, encoding="utf-8", errors="replace"):
        m = READ.search(line)
        if m:
            cur["prompt_read"], cur["prompt_total"], cur["read_s"] = num(m[1]), num(m[2]), float(m[3])
            continue
        m = TOOL.search(line)
        if m:
            cur["tool"] = m[1]
            continue
        m = LIMIT.search(line)
        if m:
            cur["thinking_limit"] = int(m[1])
            continue
        m = DONE.search(line)
        if m:
            finish = m[4]
            if finish == "length" and run == "1":
                label = "warmup"
            else:
                label = run
            rows.append({
                "run": label,
                "prompt_total": cur.get("prompt_total", ""),
                "prompt_read": cur.get("prompt_read", ""),
                "read_s": cur.get("read_s", ""),
                "tokens": int(m[1]),
                "total_s": float(m[2]),
                "tok_s": float(m[3]),
                "finish": finish,
                "last_tool_call": cur.get("tool", ""),
                "thinking_limit": cur.get("thinking_limit", ""),
            })
            if run == "check":
                run = "1"
            elif label == "warmup":
                run = "2"
            cur = {}
    with open(dst, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    for r in ("1", "2"):
        v = [x["tok_s"] for x in rows if x["run"] == r and x["tokens"] >= 200]
        if v:
            print(f"run {r}: {len([x for x in rows if x['run'] == r])} requests, "
                  f"{len(v)} with >=200 tokens, median {statistics.median(v):.1f} tok/s")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
