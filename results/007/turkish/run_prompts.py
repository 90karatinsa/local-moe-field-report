import json, sys, time, urllib.request, re, unicodedata
URL = 'http://127.0.0.1:12341/v1/chat/completions'
P = [
 "Bir kafede çalışan arkadaşıma, müşteriye kibarca 'siparişiniz gecikecek' demesi için üç farklı cümle öner.",
 "Bir dikdörtgenin kısa kenarı 7,5 cm, uzun kenarı kısa kenarın 2,4 katı. Alanı ve çevresi kaç? Adım adım çöz.",
 "Mekanik bir klavyede anahtarın nasıl çalıştığını kısaca Türkçe anlat.",
 "Osmanlı'da 'Lale Devri' neden bu adı aldı? Dört cümleyle anlat.",
 "Yarın yazılım mühendisliği iş görüşmem var. Nasıl hazırlanmalıyım? Kısa maddeler.",
 "Şu Python kodunda sorun var mı, açıkla: def bul(liste, hedef):\n    for i in range(len(liste)):\n        if liste[i] == hedef:\n            return i",
 "Bir arkadaşıma doğum günü mesajı yazmama yardım et, esprili olsun.",
 "Güneş paneli verimliliği neden sıcakta düşer? Teknik ama anlaşılır anlat.",
 "Kısa bir e-posta yaz: müşteriye projenin iki gün gecikeceğini bildir, özür dile.",
 "Web sunucusu yazmak için Rust mı Go mu seçerdin, neden? Kısa tut.",
]
out = []
for i, p in enumerate(P, 1):
    body = {'model': sys.argv[2], 'messages': [{'role': 'user', 'content': p}], 'max_tokens': 1500, 'temperature': 0.0, 'reasoning_effort': 'low'}
    t = time.time()
    r = urllib.request.urlopen(urllib.request.Request(URL, json.dumps(body).encode(), {'Content-Type': 'application/json'}), timeout=600)
    d = json.loads(r.read())
    c = d['choices'][0]['message'].get('content') or ''
    yab = sorted({ch for ch in c if ord(ch) > 0x2000 and unicodedata.category(ch).startswith('L')})
    tr = sorted({ch for ch in c if ch in 'çğıöşüÇĞİÖŞÜ'})
    out.append({'no': i, 'istem': p, 'cevap': c, 'sure': round(time.time() - t, 1), 'yabanci_harf': yab, 'tr_harf': tr,
                'bitis': d['choices'][0].get('finish_reason')})
    print(f'--- {i} ({out[-1]["sure"]} sn, bitis {out[-1]["bitis"]}, yabanci {yab}, tr harf {tr})', flush=True)
json.dump(out, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
