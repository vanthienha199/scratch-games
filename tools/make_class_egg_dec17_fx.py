import json, os, sys, zipfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_class_egg_dec17 as base
from make_tap_frog import Blocks, asset, costume, sprite, POP
from make_my_mystery_egg_simple import SKY, EGG

ROOT = base.ROOT
OUT = base.OUT

def space_svg():
    z = zipfile.ZipFile(os.path.join(ROOT, 'Pokemon_Egg_Game.sb3'))
    pj = json.loads(z.read('project.json'))
    st = [t for t in pj['targets'] if t['isStage']][0]
    c = [c for c in st['costumes'] if c['name'] == 'Space'][0]
    return z.read(c['md5ext']).decode()

def blocks(n):
    k = Blocks('f')
    def menu_costume(name):
        m = k.new('looks_costume', fields={'COSTUME': [name, None]}, shadow=True)
        b = k.new('looks_switchcostumeto', {'COSTUME': [1, m]}); k.child(b, m); return b
    def costume_random(lo, hi):
        r = k.rand(lo, hi); m = k.new('looks_costume', fields={'COSTUME': ['egg', None]}, shadow=True)
        b = k.new('looks_switchcostumeto', {'COSTUME': [3, r, m]}); k.child(b, r); k.child(b, m); return b
    def backdrop(name):
        m = k.new('looks_backdrops', fields={'BACKDROP': [name, None]}, shadow=True)
        b = k.new('looks_switchbackdropto', {'BACKDROP': [1, m]}); k.child(b, m); return b
    def say(text, secs=None):
        if secs is None: return k.new('looks_say', {'MESSAGE': [1, [10, text]]})
        return k.new('looks_sayforsecs', {'MESSAGE': [1, [10, text]], 'SECS': [1, [4, str(secs)]]})
    def say_join(prefix):
        nm = k.new('looks_costumenumbername', fields={'NUMBER_NAME': ['name', None]})
        j = k.new('operator_join', {'STRING1': [1, [10, prefix]], 'STRING2': [3, nm, [10, '']]}); k.child(j, nm)
        s = k.new('looks_say', {'MESSAGE': [3, j, [10, '']]}); k.child(s, j); return s
    def eset(e, v): return k.new('looks_seteffectto', {'VALUE': [1, [4, str(v)]]}, {'EFFECT': [e, None]})
    def echg(e, v): return k.new('looks_changeeffectby', {'CHANGE': [1, [4, str(v)]]}, {'EFFECT': [e, None]})
    def schg(v): return k.new('looks_changesizeby', {'CHANGE': [1, [4, str(v)]]})
    def sset(v): return k.new('looks_setsizeto', {'SIZE': [1, [4, str(v)]]})
    def wait(s): return k.new('control_wait', {'DURATION': [1, [5, str(s)]]})
    def turn(d): return k.new('motion_turnright', {'DEGREES': [1, [4, str(d)]]})
    def dy(v): return k.new('motion_changeyby', {'DY': [1, [4, str(v)]]})
    def rep(nn, body):
        r = k.new('control_repeat', {'TIMES': [1, [6, str(nn)]]}); k.substack(r, body); return r
    def snd():
        m = k.new('sound_sounds_menu', fields={'SOUND_MENU': ['pop', None]}, shadow=True)
        p = k.new('sound_play', {'SOUND_MENU': [1, m]}); k.child(p, m); return p
    def reset():
        return [k.new('looks_cleargraphiceffects'), sset(100), k.new('motion_pointindirection', {'DIRECTION': [1, [8, '90']]}),
                k.new('motion_gotoxy', {'X': [1, [4, '0']], 'Y': [1, [4, '-20']]}), backdrop('Sky'), menu_costume('egg')]
    flag = k.new('event_whenflagclicked')
    k.script(40, 40, flag, reset() + [say('Click the egg! Which class animal will hatch?')])
    clicked = k.new('event_whenthisspriteclicked')
    body = reset() + [
        say('The egg is shaking...', 1),
        rep(6, [turn(12), wait(0.05), turn(-24), wait(0.05), turn(12)]),
        say('It is glowing!', 0.6),
        rep(3, [eset('brightness', 70), wait(0.1), eset('brightness', 0), wait(0.1)]),
        snd(), backdrop('Space'), say('CRACK!', 0.5),
        costume_random(2, n + 1), sset(30), eset('whirl', 300),
        rep(25, [schg(4), echg('whirl', -12), echg('color', 12)]),
        eset('color', 0), eset('whirl', 0),
        say_join('WOW! You hatched the '),
        rep(3, [dy(20), wait(0.1), dy(-20), wait(0.1)]),
    ]
    k.script(40, 300, clicked, body)
    return k.b

def main():
    files = {}
    pop = open(POP, 'rb').read(); ph, pfn = asset(pop, 'wav'); files[pfn] = pop
    pop_sound = {'name': 'pop', 'assetId': ph, 'dataFormat': 'wav', 'format': '', 'rate': 22050, 'sampleCount': 2646, 'md5ext': pfn}
    cos = [costume('egg', EGG, 70, 85, files)]
    found = []
    import glob
    for name, pat in base.WANT:
        m = sorted(glob.glob(base.DL + pat))
        if m: cos.append(base.png_costume(name, m[-1], files)); found.append(name)
    stage = {'isStage': True, 'name': 'Stage', 'variables': {}, 'lists': {}, 'broadcasts': {}, 'blocks': {}, 'comments': {}, 'currentCostume': 0,
             'costumes': [costume('Sky', SKY, 240, 180, files), costume('Space', space_svg(), 240, 180, files)], 'sounds': [], 'volume': 100, 'layerOrder': 0,
             'tempo': 60, 'videoTransparency': 50, 'videoState': 'on', 'textToSpeechLanguage': None}
    egg = sprite('Egg', 1, 0, -20, True, cos, [pop_sound], blocks(len(found)))
    project = {'targets': [stage, egg], 'monitors': [], 'extensions': [], 'meta': {'semver': '3.0.0', 'vm': '0.2.0', 'agent': ''}}
    with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('project.json', json.dumps(project))
        for fn, data in files.items(): z.writestr(fn, data)
    print(OUT, 'animals:', found, 'size', os.path.getsize(OUT))

if __name__ == '__main__':
    main()
