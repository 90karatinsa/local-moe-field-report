import json, sys
p = sys.argv[1]
t = json.load(open(p, encoding='utf-8'))
assert t['pre'] == 'qwen4', t['pre']
t['pre'] = 'qwen35'
json.dump(t, open(p, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('pre ->', t['pre'])
