# Make the egg click start the game only once: a tap while the code question is open no longer restarts it with a new code.
import json, sys, zipfile, os
src, dst = sys.argv[1], sys.argv[2]
z = zipfile.ZipFile(src)
pj = json.loads(z.read('project.json'))
stage = [t for t in pj['targets'] if t['isStage']][0]
BV, BB = 'busyVarNR', 'crackMsgNR'
stage['variables'][BV] = ['busy', 0]
stage['broadcasts'][BB] = 'crack egg'
n = 0
for t in pj['targets']:
    if t['isStage']: continue
    B = t['blocks']
    hats = [k for k, b in B.items() if isinstance(b, dict) and b.get('opcode') == 'event_whenthisspriteclicked' and b.get('topLevel')]
    for h in hats:
        n += 1
        hb = B[h]
        hb['opcode'] = 'event_whenbroadcastreceived'
        hb['fields'] = {'BROADCAST_OPTION': ['crack egg', BB]}
        first = hb['next']
        setb = 'nrSet1' + h
        B[setb] = {'opcode': 'data_setvariableto', 'next': first, 'parent': h, 'inputs': {'VALUE': [1, [10, '1']]}, 'fields': {'VARIABLE': ['busy', BV]}, 'shadow': False, 'topLevel': False}
        hb['next'] = setb
        if first: B[first]['parent'] = setb
        last = setb
        while B[last]['next']: last = B[last]['next']
        endb = 'nrSet0' + h
        B[endb] = {'opcode': 'data_setvariableto', 'next': None, 'parent': last, 'inputs': {'VALUE': [1, [10, '0']]}, 'fields': {'VARIABLE': ['busy', BV]}, 'shadow': False, 'topLevel': False}
        B[last]['next'] = endb
        # new click script: if busy = 0 then broadcast crack egg
        ch, cif, ceq, cbc, cmenu = 'nrHat' + h, 'nrIf' + h, 'nrEq' + h, 'nrBc' + h, 'nrMenu' + h
        B[ch] = {'opcode': 'event_whenthisspriteclicked', 'next': cif, 'parent': None, 'inputs': {}, 'fields': {}, 'shadow': False, 'topLevel': True, 'x': 600, 'y': 40}
        B[ceq] = {'opcode': 'operator_equals', 'next': None, 'parent': cif, 'inputs': {'OPERAND1': [3, [12, 'busy', BV], [10, '']], 'OPERAND2': [1, [10, '0']]}, 'fields': {}, 'shadow': False, 'topLevel': False}
        B[cmenu] = {'opcode': 'event_broadcast_menu', 'next': None, 'parent': cbc, 'inputs': {}, 'fields': {'BROADCAST_OPTION': ['crack egg', BB]}, 'shadow': True, 'topLevel': False}
        B[cbc] = {'opcode': 'event_broadcast', 'next': None, 'parent': cif, 'inputs': {'BROADCAST_INPUT': [1, cmenu]}, 'fields': {}, 'shadow': False, 'topLevel': False}
        B[cif] = {'opcode': 'control_if', 'next': None, 'parent': ch, 'inputs': {'CONDITION': [2, ceq], 'SUBSTACK': [2, cbc]}, 'fields': {}, 'shadow': False, 'topLevel': False}
    # green flag resets busy
    for k, b in list(B.items()):
        if isinstance(b, dict) and b.get('opcode') == 'event_whenflagclicked' and b.get('topLevel'):
            r = 'nrFlag' + k
            B[r] = {'opcode': 'data_setvariableto', 'next': b['next'], 'parent': k, 'inputs': {'VALUE': [1, [10, '0']]}, 'fields': {'VARIABLE': ['busy', BV]}, 'shadow': False, 'topLevel': False}
            if b['next']: B[b['next']]['parent'] = r
            b['next'] = r
with zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED) as o:
    for name in z.namelist():
        o.writestr(name, json.dumps(pj) if name == 'project.json' else z.read(name))
print('patched click scripts:', n, '->', dst)
