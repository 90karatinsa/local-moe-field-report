"""hiz_olc.py <api> <model> <etiket> - Strata'da ayni istemle 2 kez uretim (ilk isinma), /metrics'ten decode tok/s, isabet, pcie payi."""
import json, sys, time, urllib.request
api, model, etiket = sys.argv[1], sys.argv[2], sys.argv[3]
ist = "Bir mekanik klavyenin anahtar mekanizmasini, PCB taramasini ve firmware akisini adim adim, ayrintili Turkce anlat."
for tur in (1, 2):
    g = {'model': model, 'messages': [{'role': 'user', 'content': ist}], 'max_tokens': 700, 'reasoning_effort': 'low', 'temperature': 0.6}
    t = time.time()
    r = urllib.request.Request(api + '/v1/chat/completions', json.dumps(g).encode(), {'Content-Type': 'application/json'})
    d = json.load(urllib.request.urlopen(r, timeout=900))
    m = json.load(urllib.request.urlopen(api + '/metrics', timeout=30))
    q = max(m.get('requests') or [{}], key=lambda r: r.get('time') or 0)  # 2 Ara: liste sirasi guvenilmez, en yeni istek
    print(f"{etiket} tur {tur}: {q.get('output_tokens')} jeton, decode {q.get('decode_tok_s')} tok/s, isabet {q.get('hit_rate')}, "
          f"pcie payi {q.get('pcie_share')}, ram blob {q.get('ram_blobs')}, dosya {q.get('file_mb')} MB, duvar {time.time()-t:.0f} sn", flush=True)
