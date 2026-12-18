import json, os, sys, zipfile, glob, subprocess, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_tap_frog import Blocks, asset, costume, sprite, POP
from make_my_mystery_egg_simple import SKY, EGG

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'Class_Egg_3_Animals.sb3')
DL = os.path.expanduser('~/Downloads/')
WANT = [('Cabbit', '*Cabbit*.png'), ('Muscle Cat', '*Muscle*Cat*.png'), ('Rainbow Reindeer Queen', '*Reindeer*Queen*.png')]

def png_costume(name, path, files):
    tmp = tempfile.mktemp(suffix='.png')
    subprocess.run(['sips', '-Z', '360', path, '--out', tmp], capture_output=True, check=True)
    data = open(tmp, 'rb').read()
    w, h = [int(x) for x in subprocess.run(['sips', '-g', 'pixelWidth', '-g', 'pixelHeight', tmp], capture_output=True, text=True).stdout.split()[-3::2]]
    hsh, fn = asset(data, 'png')
    files[fn] = data
    return {'name': name, 'bitmapResolution': 2, 'dataFormat': 'png', 'assetId': hsh, 'md5ext': fn,
            'rotationCenterX': w // 2, 'rotationCenterY': h // 2}

def blocks(n):
    k = Blocks('e')
    def to_egg():
        menu = k.new('looks_costume', fields={'COSTUME': ['egg', None]}, shadow=True)
        b = k.new('looks_switchcostumeto', {'COSTUME': [1, menu]}); k.child(b, menu); return b
    flag = k.new('event_whenflagclicked')
    k.script(40, 40, flag, [to_egg(), k.new('looks_say', {'MESSAGE': [1, [10, 'Click the egg! Which class animal will hatch?']]})])
    clicked = k.new('event_whenthisspriteclicked')
    smenu = k.new('sound_sounds_menu', fields={'SOUND_MENU': ['pop', None]}, shadow=True)
    play = k.new('sound_play', {'SOUND_MENU': [1, smenu]}); k.child(play, smenu)
    crack = k.new('looks_sayforsecs', {'MESSAGE': [1, [10, 'Crack!']], 'SECS': [1, [4, '1']]})
    r = k.rand(2, n + 1)
    menu = k.new('looks_costume', fields={'COSTUME': ['egg', None]}, shadow=True)
    sw = k.new('looks_switchcostumeto', {'COSTUME': [3, r, menu]}); k.child(sw, r); k.child(sw, menu)
    nm = k.new('looks_costumenumbername', fields={'NUMBER_NAME': ['name', None]})
    jn = k.new('operator_join', {'STRING1': [1, [10, 'You hatched the ']], 'STRING2': [3, nm, [10, '']]}); k.child(jn, nm)
    say = k.new('looks_say', {'MESSAGE': [3, jn, [10, '']]}); k.child(say, jn)
    k.script(40, 240, clicked, [play, crack, sw, say])
    return k.b

def main():
    files = {}
    pop = open(POP, 'rb').read(); ph, pfn = asset(pop, 'wav'); files[pfn] = pop
    pop_sound = {'name': 'pop', 'assetId': ph, 'dataFormat': 'wav', 'format': '', 'rate': 22050, 'sampleCount': 2646, 'md5ext': pfn}
    cos = [costume('egg', EGG, 70, 85, files)]
    found = []
    for name, pat in WANT:
        m = sorted(glob.glob(DL + pat))
        if m: cos.append(png_costume(name, m[-1], files)); found.append(name)
    stage = {'isStage': True, 'name': 'Stage', 'variables': {}, 'lists': {}, 'broadcasts': {}, 'blocks': {}, 'comments': {}, 'currentCostume': 0,
             'costumes': [costume('Sky', SKY, 240, 180, files)], 'sounds': [], 'volume': 100, 'layerOrder': 0,
             'tempo': 60, 'videoTransparency': 50, 'videoState': 'on', 'textToSpeechLanguage': None}
    egg = sprite('Egg', 1, 0, -20, True, cos, [pop_sound], blocks(len(found)))
    project = {'targets': [stage, egg], 'monitors': [], 'extensions': [], 'meta': {'semver': '3.0.0', 'vm': '0.2.0', 'agent': ''}}
    with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('project.json', json.dumps(project))
        for fn, data in files.items(): z.writestr(fn, data)
    print(OUT, 'animals:', found, 'size', os.path.getsize(OUT))

if __name__ == '__main__':
    main()
