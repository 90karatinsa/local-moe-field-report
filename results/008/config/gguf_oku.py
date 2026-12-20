import struct, sys, re, os, collections
# GGUF v3 tensor bilgisi okuyucu (yalniz baslik; agirliklari okumaz)
BOYUT = {  # tip: (blok_eleman, blok_bayt)
 0:(1,4),1:(1,2),2:(32,18),3:(32,20),6:(32,22),7:(32,24),8:(32,34),9:(32,36),
 10:(256,84),11:(256,110),12:(256,144),13:(256,176),14:(256,210),15:(256,292),
 16:(256,66),17:(256,74),18:(256,98),19:(256,50),20:(32,18),21:(256,110),22:(256,82),
 23:(256,136),24:(1,1),25:(1,2),26:(1,4),27:(1,8),28:(1,8),29:(256,56),30:(1,2),
 34:(256,54),35:(256,66),39:(32,17)}
AD = {0:'F32',1:'F16',8:'Q8_0',30:'BF16',39:'MXFP4',12:'Q4_K',14:'Q6_K',34:'TQ1_0',35:'TQ2_0'}
KEEP = set()
def oku(yol):
    f = open(yol, 'rb')
    assert f.read(4) == b'GGUF'
    ver, nt, nkv = struct.unpack('<IQQ', f.read(20))
    def s():
        n = struct.unpack('<Q', f.read(8))[0]; return f.read(n).decode('utf-8', 'ignore')
    def deger(t):
        sz = {0:1,1:1,2:2,3:2,4:4,5:4,6:4,7:1,10:8,11:8,12:8}
        if t == 8: return s()
        if t == 9:
            it, n = struct.unpack('<IQ', f.read(12))
            return [deger(it) for _ in range(n)]
        fm = {0:'<B',1:'<b',2:'<H',3:'<h',4:'<I',5:'<i',6:'<f',7:'<?',10:'<Q',11:'<q',12:'<d'}[t]
        return struct.unpack(fm, f.read(sz[t]))[0]
    meta = {}
    for _ in range(nkv):
        k = s(); t = struct.unpack('<I', f.read(4))[0]; v = deger(t)
        meta[k] = v if (not isinstance(v, list) or len(v) < 8 or k in KEEP) else f'<liste {len(v)}>'
    tl = []
    for _ in range(nt):
        ad = s(); nd = struct.unpack('<I', f.read(4))[0]
        dims = struct.unpack('<' + 'Q'*nd, f.read(8*nd)); tip, off = struct.unpack('<IQ', f.read(12))
        tl.append((ad, dims, tip, off))
    basl = f.tell(); hiz = meta.get('general.alignment', 32)
    veri0 = (basl + hiz - 1) // hiz * hiz
    return meta, tl, veri0, os.path.getsize(yol)
def kat(ad):
    d = re.sub(r'blk\.\d+\.', 'blk.*.', ad)
    return d
if __name__ == '__main__':
    toplam = collections.OrderedDict(); sayi = collections.Counter(); tipler = {}
    meta0 = None
    for yol in sys.argv[1:]:
        meta, tl, v0, boy = oku(yol)
        if meta0 is None: meta0 = meta
        for ad, dims, tip, off in tl:
            el = 1
            for d in dims: el *= d
            be, bb = BOYUT.get(tip, (1, 0))
            bayt = el // be * bb
            k = kat(ad)
            toplam[k] = toplam.get(k, 0) + bayt; sayi[k] += 1; tipler.setdefault(k, set()).add(AD.get(tip, tip))
    print('--- onemli metadata')
    for k, v in meta0.items():
        if any(x in k for x in ('arch', 'block_count', 'expert', 'embedding_length', 'context_length', 'head_count', 'feed_forward', 'layer', 'nextn', 'mtp', 'indexer', 'sparse', 'shortcut', 'stream')):
            print(' ', k, '=', v)
    print('--- tensor kaliplari (bayt GiB)')
    gt = 0
    for k, b in sorted(toplam.items(), key=lambda x: -x[1]):
        gt += b
        print(f'{b/2**30:8.3f} GiB  x{sayi[k]:4d}  {",".join(sorted(map(str, tipler[k])))}  {k}')
    print(f'TOPLAM {gt/2**30:.2f} GiB')
    ex = sum(b for k, b in toplam.items() if '_exps' in k)
    print(f'_exps toplam {ex/2**30:.2f} GiB ; digerleri {(gt-ex)/2**30:.2f} GiB')
