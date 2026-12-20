import sys, os, re, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gguf_oku as G
moe, dens, attn, ssm, idx, fl = set(), set(), set(), set(), set(), collections.defaultdict(dict)
for yol in sys.argv[1:]:
    meta, tl, v0, boy = G.oku(yol)
    for ad, dims, tip, off in tl:
        m = re.match(r'blk\.(\d+)\.(.*)', ad)
        if not m: continue
        b, r = int(m.group(1)), m.group(2)
        el = 1
        for d in dims: el *= d
        be, bb = G.BOYUT.get(tip, (1,0)); bayt = el // be * bb
        fl[b][r] = bayt
        if r == 'ffn_down_exps.weight': moe.add(b)
        if r == 'ffn_down.weight': dens.add(b)
        if r == 'attn_q.weight': attn.add(b)
        if r.startswith('ssm_conv1d'): ssm.add(b)
        if r.startswith('indexer.'): idx.add(b)
print('MoE bloklari  :', sorted(moe), len(moe))
print('Dense FFN     :', sorted(dens))
print('FFN yok       :', sorted(set(range(40)) - moe - dens))
print('indexer       :', sorted(idx))
print('ssm           :', sorted(ssm))
print('attn_q var    :', len(attn))
ex = {b: fl[b].get('ffn_down_exps.weight', 0) + fl[b].get('ffn_up_exps.weight', 0) for b in moe}
bl = {b: sum(v for k, v in fl[b].items() if '_exps' not in k) for b in fl}
print('blok basina uzman GiB (ilk 3):', [(b, round(ex[b]/2**30, 3)) for b in sorted(ex)[:3]])
print('ncmoe -> GPU\'da kalan uzman katman sayisi ve GiB (blok >= N):')
for n in (18,20,22,23,24,25,26,28,30,32,34,36,38,40):
    k = [b for b in moe if b >= n]
    print(f'  ncmoe={n:2d}: {len(k):2d} MoE katmani GPU\'da = {sum(ex[b] for b in k)/2**30:6.2f} GiB')
