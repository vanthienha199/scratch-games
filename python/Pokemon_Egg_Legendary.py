import random
import time
import base64
import json

EGG = r"""
                .-~~~-.
              .'  * .  '.
             /  .   *   .\
            |  *  .   *   |
            |   .   *   . |
             \  *  .   * /
              '.   *   .'
                '-...-'
"""

CRACK = r"""
                .-~~~-.
              .' /\/\  '.
             /  /    \/  \
            |  /  /\  \   |    CRACK!
            |     \/   \  |
             \  /\      /
              '.  \/  .'
                '-...-'
"""

BOOM = r"""
             \   .  |  .   /
           .  \  *  |  *  /  .
        - - -  *  POOF!  *  - - -
           .  /  *  |  *  \  .
             /   .  |  .   \
"""

MONSTERS = {
    "COMMON": [
        ("SPROUTLE", r"""
               _\|/_
              (o   o)
             (   v   )
              \_____/
              /|   |\
             ~~     ~~
"""),
        ("PEBBLIT", r"""
              ______
            /  .  . \
           |   (__)  |
           |  \____/ |
            \_______/
             ||   ||
"""),
        ("PUFFCHICK", r"""
               __
             <(o )___
              ( ._> /
               `---'
"""),
    ],
    "RARE": [
        ("SPARKMOUSE", r"""
             /\       /\
            /  \_____/  \
           |   o     o   |   ~zap~
           |  (_  ^  _)  |    /
            \   \___/   /    /_
             '--/   \--'    /
               /_____\
"""),
        ("BUBBLE TURTLE", r"""
                 _____
              .-'     '-.
             /  o  o  o  \   o  O
       (o_o)|  o  o  o  o |
        \__/ \___________/
            _/  |     |  \_
"""),
    ],
    "EPIC": [
        ("SHADOW CAT", r"""
            /\_____/\
           /  o   o  \
          (  ==  ^  == )
           )         (
          (  )     (  )
         ( (  )   (  ) )
        (__(__)___(__)__)
"""),
        ("FROST OWL", r"""
             *   ,___,   *
                 (O,O)
            *   /)___)\   *
               ( ;;;;; )
            *   \_____/   *
                 "   "
"""),
        ("WIND HAWK", r"""
               __
             /'{>
         ____) (____
       //'--;   ;--'\\
      ///////\_/\\\\\\
             m m
"""),
        ("JELLY GHOST", r"""
            .-~~~-.
           / o   o \
          |    ^    |
          |  \___/  |
          | ~ ~ ~ ~ |
           \/\/\/\/
"""),
    ],
}

# Legendary, Mythic and COSMIC monsters are hidden. NO PEEKING!
SECRET = (
    "eyJMRUdFTkRBUlkiOiBbWyJUSFVOREVSIEZPWCIsICJcbiAgICAqICAuICAqICAg"
    "ICAqICAgIC4gICAqICAgIC4gICpcbiAgICAgICAgL1xcICAgICAgICAgICAgICAg"
    "IC9cXFxuICAgICAgIC8gIFxcX19fX19fX19fX19fX18vICBcXFxuICAgICAgfCAg"
    "IH5+ICAgICAgICAgIH5+ICAgICB8XG4gICAgICB8ICAgKEApICAgICAgICAoQCkg"
    "ICAgIHxcbiAgICAgICBcXCAgICAgICAgL1xcICAgICAgICAgIC9cbiAgICAgICAg"
    "XFwgICAgICBcXF9fLyAgICAgICAgLyAgICAgWkFQIVxuICAgICAgICAgXFxfX19f"
    "X19fX19fX19fX19fLyAgICAgL1xuICAgICAgICAgIC8gICAvICAgICAgXFwgICBc"
    "XCAgICAgL1xuICAgIH5+fn5+fn4gVEhVTkRFUiBGT1ggfn5+fn5+IC9fXG4iXSwg"
    "WyJCTEFaRSBQSE9FTklYIiwgIlxuICAgICAgICAgIC4gICAgXFwgIHwgIC8gICAg"
    "LlxuICAgICAgICAgXFwgXFwgICAgXFwgfCAvICAgIC8gL1xuICAgICAgIFxcICBc"
    "XCBcXCAgICAobz4gICAgLyAvICAvXG4gICAgICAgIFxcICBcXCBcXF9fLyBcXCBc"
    "XF9fLyAvICAvXG4gICAgICAgICAnLS0uX18gICggKSAgX18uLS0nXG4gICAgICAg"
    "ICAgICAgICBcXCAvIFxcIC9cbiAgICAgICAgICAgICAgIC8gXFwgLyBcXFxuICAg"
    "ICAgICAgICAgICAnLScgICAnLSdcbiAgICAgICAgICB+IEJMQVpFIFBIT0VOSVgg"
    "flxuIl0sIFsiT0NFQU4gTEVWSUFUSEFOIiwgIlxuICAgICAgICAgICAgICAgICAg"
    "ICAgIC5cbiAgICAgICAgICAgICAgICAgICAgIFwiOlwiXG4gICAgICAgICAgICAg"
    "ICAgICAgX19fOl9fX18gICAgIHxcIlxcL1wifFxuICAgICAgICAgICAgICAgICAs"
    "JyAgICAgICAgYC4gICAgXFwgIC9cbiAgICAgICAgICAgICAgICAgfCAgTyAgICAg"
    "ICAgXFxfX18vICB8XG4gICAgICAgICAgICAgICB+Xn5efl5+Xn5efl5+Xn5efl5+"
    "Xn5efl5+XG4gICAgICAgICAgICAgfiBPQ0VBTiBMRVZJQVRIQU4gflxuIl0sIFsi"
    "TU9PTiBXT0xGIEtJTkciLCAiXG4gICAgICAgIC4tLiAgICAgICAgICAgIC9cXCAg"
    "ICAgL1xcXG4gICAgICAgKCAgICkgICAqICAgICAgLyAgXFxfX18vICBcXFxuICAg"
    "ICAgICAnLScgICAgICAgICAgKCAgTyAgICAgTyAgKVxuICAgICAgICAgICAgICAg"
    "ICAgICAgIFxcICAgIF4gICAgL1xuICAgICAgICAgICogICAgLiAgICAgICBcXCAg"
    "XFxfLyAgL1xuICAgICAgICAgICAgICAgICAgICAgIC8nLS5fX18uLSdcXFxuICAg"
    "ICAgICAgICAgICAgICAgICAgLyAgVyBPIEwgRiAgXFxcbiAgICAgICAgICAgIH4g"
    "TU9PTiBXT0xGIEtJTkcgflxuIl0sIFsiQ1JZU1RBTCBHT0xFTSIsICJcbiAgICAg"
    "ICAgICAgICAgIF8vXFxfXG4gICAgICAgICAgICBfXy8gPD4gXFxfX1xuICAgICAg"
    "ICAgICB8ICBbT11bT10gIHxcbiAgICAgICAgICAgfCAgIFxcX18vICAgfFxuICAg"
    "ICAgICAgL1xcfF9fX19fX19fX198L1xcXG4gICAgICAgIC8gIC8gIC9cXCAgL1xc"
    "ICBcXCAgXFxcbiAgICAgICAvX18vICAvX19cXC9fX1xcICBcXF9fXFxcbiAgICAg"
    "ICAgICAgIHwgIHwgIHwgIHxcbiAgICAgICAgICAgIHxfX3wgIHxfX3xcbiAgICAg"
    "ICAgICB+IENSWVNUQUwgR09MRU0gflxuIl0sIFsiU1RPUk0gQkVBUiIsICJcbiAg"
    "ICAgICAgICBfXyAgICAgICAgIF9fXG4gICAgICAgICAvICBcXC4tXCJ+XCItLi8g"
    "IFxcXG4gICAgICAgICBcXCAgICAtICAgLSAgICAvXG4gICAgICAgICAgfCAgIG8g"
    "ICBvICAgfFxuICAgICAgICAgIFxcICAuLScnJy0uICAvXG4gICAgICAgICAgICct"
    "XFxfX1lfXy8tJ1xuICAgICAgICAgICAgICBgLS0tYFxuICAgICAgICAgICB+IFNU"
    "T1JNIEJFQVIgflxuIl0sIFsiQVVST1JBIFNUQUciLCAiXG4gICAgICAgICAgXFx8"
    "LyAgICAgICAgIFxcfC9cbiAgICAgICAgICAgXFxcXCAgIF8gXyAgIC8vXG4gICAg"
    "ICAgICAgICBcXFxcIChvIG8pIC8vXG4gICAgICAgICAgICAgXFwgIFxcdi8gIC9c"
    "biAgICAgICAgICAgICAgfCAgICAgfFxuICAgICAgICAgICAgIC98ICAgICB8XFxc"
    "biAgICAgICAgICAgIC9ffF9fX19ffF9cXFxuICAgICAgICAgICB+IEFVUk9SQSBT"
    "VEFHIH5cbiJdLCBbIkdPTERFTiBHUklGRklOIiwgIlxuICAgICAgICAgICBfICAg"
    "IF9fXyAgICBfXG4gICAgICAgICAgLyBcXF9fLyBvIFxcX18vIFxcXG4gICAgICAg"
    "ICAgXFwgICAgIF9fPiAgICAgL1xuICAgICAgIF9fXy8gICAgLyAgIFxcICAgIFxc"
    "X19fXG4gICAgICAvX19fICAgIC8gICAgIFxcICAgIF9fX1xcXG4gICAgICAgICAg"
    "XFxfXy8gIHwgfCAgXFxfXy9cbiAgICAgICAgICAgICAgICBeIF5cbiAgICAgICAg"
    "IH4gR09MREVOIEdSSUZGSU4gflxuIl1dLCAiTVlUSElDIjogW1siVk9JRCBUSVRB"
    "TiIsICJcbiAgICAgLiAgICogICAgLiAgICAqICAgIC4gICAgKiAgICAuXG4gICAg"
    "ICAgICAqICAgXy4uLS0tLS0uLl8gICAqXG4gICAgICAgICAgLi0nICAuICAqICAu"
    "ICAnLS5cbiAgICAgICAgLicgICAoTykgICAgIChPKSAgICcuXG4gICAgICAgLyAg"
    "ICAuICAgIF9fXyAgICAuICAgIFxcICAgICAqXG4gICAgICB8ICAgKiAgICAgXFxf"
    "X18vICAgICAqICAgfFxuICAgICAgIFxcICAgLiAgIF9fX19fX18gICAuICAgL1xu"
    "ICAgICAgICAnLl8gICAvICogKiAqIFxcICAgXy4nXG4gICAgICogICAgICctL19f"
    "X19fX19fX1xcLScgICAgKlxuICAgICAgICAgICAgfiBWT0lEIFRJVEFOIH5cbiJd"
    "LCBbIlNUQVIgR1VBUkRJQU4iLCAiXG4gICAgICAgICAgICAgICAgICAuXG4gICAg"
    "ICAgICAgICAgICAgIC8qXFxcbiAgICAgICAgKiAgICAgICAvICogXFwgICAgICAg"
    "KlxuICAgICAgX19fXy4tLS0tJyAgKiAgJy0tLS0uX19fX1xuICAgICAgJy0uICAg"
    "IChPKSAgLiAgKE8pICAgIC4tJ1xuICAgICAgICAgJy0uICAgIFxcX19fLyAgICAu"
    "LSdcbiAgICAgICAgICAgIC8gKiAuLV4tLiAqIFxcXG4gICAgICAgICAgIC9fLi0n"
    "ICAgICAnLS5fXFxcbiAgICAgICAgICB+IFNUQVIgR1VBUkRJQU4gflxuIl0sIFsi"
    "Q0VMRVNUSUFMIFdIQUxFIiwgIlxuICAgICAgICogICAgICAgIC4gICAgICAgKiAg"
    "ICAgIC4gICAgICpcbiAgICAgICAgICAgICBfX19fX19fX19fX19fX1xuICAgICAg"
    "ICAuLX5+fiAqICAgIC4gICAgKiAgfn5+LS4gICAgICBfX1xuICAgICAgLicgICAo"
    "TykgICAgICAgICAuICAgICAgICAnLiAgLyAgL1xuICAgICB8ICAgKiAgICAgIF9f"
    "XyAgICAgICAgICogICAgfF8vICAvXG4gICAgICAnLiAgICAgICBcXF9fXy8gICAu"
    "ICAgICAgICAuJyAgICBcXFxuICAgICAgICAnLS5fX19fX19fX19fX19fX19fX18u"
    "LScgXFxfX1xcXG4gICAgICogICAgIC4gICAgICAqICAgICAgIC4gICAgICpcbiAg"
    "ICAgICAgICB+IENFTEVTVElBTCBXSEFMRSB+XG4iXV0sICJDT1NNSUMiOiBbWyJH"
    "QUxBWFkgRVRFUk5BTCIsICJcbiAgICs9PT09PT09PT09PT09PT09PT09PT09PT09"
    "PT09PT09PT09PT09PT09PT09PT09PT09K1xuICAgfCAgIC4gICAqICAgLiAgICsg"
    "ICAuICAgKiAgIC4gICArICAgLiAgICogICAuICAgICB8XG4gICB8ICAgICAgICsg"
    "ICAgLiAgICAgXy4uLS09PT09PS0tLi5fICAgICAuICAgICsgICAgIHxcbiAgIHwg"
    "ICAgKiAgICAgIC4gICAuLScgICAqICAgLiAgICogICAnLS4gICAuICAgICAgKiAg"
    "fFxuICAgfCAgICAgIC4gICAgICAuJyAgIC4tfn4tLiAgIC4tfn4tLiAgICcuICAg"
    "ICAgLiAgICB8XG4gICB8ICAgICsgICAgICAgLyAgICAoIChAKSAgKSAoICAoQCkg"
    "KSAgICBcXCAgICAgICArICB8XG4gICB8ICAgICAgICogICB8ICAgICAgJy1+fi0n"
    "ICAvXFwgJy1+fi0nICAgIHwgICAqICAgICB8XG4gICB8ICAgIC4gICAgICB8ICAg"
    "KiAgICAgICAgIC9fX1xcICAgICAgICAqIHwgICAgICAuICB8XG4gICB8ICAgICAg"
    "ICsgICAgXFwgICAgJy5fX19fX19fX19fX19fX18uJyAgLyAgICArICAgICB8XG4g"
    "ICB8ICAgICogICAgICAgICcuICAgIFxcICAqICogKiAqICogIC8gIC4nICAgICAg"
    "ICAqICB8XG4gICB8ICAgICAgIC4gICAgICAgJy0uXyAnLS0tLS0tLS0tLScgXy4t"
    "JyAgICAgICAuICAgIHxcbiAgIHwgICAgKyAgICAgICBfXy4tJyAgIHx8ICAgICAg"
    "ICB8fCAgICctLl9fICAgICAgICsgfFxuICAgfCAgICAgICAqICAuJyAgICogICAg"
    "fHwgICAqKiAgIHx8ICAgICogICAnLiAgKiAgICB8XG4gICB8ICAgIC4gICAgKCAg"
    "fiB+ICAgRyBBIEwgQSBYIFkgICB+IH4gICAgICApICAgIC4gIHxcbiAgIHwgICAg"
    "ICAgKyAgJy0uX19fXyBFIFQgRSBSIE4gQSBMIF9fX18uLScgICsgICAgICAgfFxu"
    "ICAgfCAgICAqICAgLiAgICsgICAuICAgKiAgIC4gICArICAgLiAgICogICAuICAg"
    "KiAgICB8XG4gICArPT09PT09PT09PT09PT09PT09PT09PT09PT09PT09PT09PT09"
    "PT09PT09PT09PT09PStcbiAgICAgICAgfiBDIE8gUyBNIEkgQyA6ICBHQUxBWFkg"
    "RVRFUk5BTCB+XG4iXSwgWyJORUJVTEEgUVVFRU4iLCAiXG4gICArPT09PT09PT09"
    "PT09PT09PT09PT09PT09PT09PT09PT09PT09PT09PT09PStcbiAgIHwgICAgICAg"
    "ICAgICAgKiAgICAuICBfL1xcXy9cXF8vXFxfICAuICAgICogICAgfFxuICAgfCAg"
    "ICAgICAgICAuICAgICAgKiAvICAqICoqICogIFxcICogICAgICAuICAgfFxuICAg"
    "fCAgICAgICAgICAgICArICAgIHwgLi1+fn5+fn4tLiB8ICAgICsgICAgICB8XG4g"
    "ICB8ICAgICAgICAqICAgICAgICAvIC8gIC4gICAgLiAgXFwgXFwgICAgICAgICog"
    "fFxuICAgfCAgICAgICAgICAgLiAgICB8IHwgIChAKSAgKEApICB8IHwgICAgLiAg"
    "ICB8XG4gICB8ICAgICAgICArICAgICAgIHwgfCAgICAgL1xcICAgICB8IHwgICAg"
    "ICAgKyB8XG4gICB8ICAgICAgICAgICAqICAgICBcXCBcXCAgJy5fXy4nICAvIC8g"
    "ICAgICogICAgfFxuICAgfCAgICAgICAgLiAgICB+fn5+flxcICctLl9fX18uLScg"
    "L35+fn5+ICAgIC4gfFxuICAgfCAgICAgICAgICAgfn4gKiB+fiAnLS5fX19fX18u"
    "LScgfn4gKiB+fiAgICB8XG4gICB8ICAgICAgICAgfn4gIC4gIH5+ICAqICBORUJV"
    "TEEgICogfn4gIC4gIH5+IHxcbiAgIHwgICAgICAgICAgICB+fiAgKiAgfn4gUSBV"
    "IEUgRSBOIH5+ICAqICB+fiAgfFxuICAgKz09PT09PT09PT09PT09PT09PT09PT09"
    "PT09PT09PT09PT09PT09PT09PT0rXG4gICAgICAgIH4gQyBPIFMgTSBJIEMgOiAg"
    "TkVCVUxBIFFVRUVOIH5cbiJdLCBbIlNVUEVSTk9WQSBMSU9OIiwgIlxuICAgKz09"
    "PT09PT09PT09PT09PT09PT09PT09PT09PT09PT09PT09PT09PT09K1xuICAgfCAg"
    "ICAgICAgICAgXFwgICBcXCAgICB8ICAgIHwgICAgLyAgIC8gICAgICB8XG4gICB8"
    "ICAgICAgICAtLSAgXFwgLi0nfn5+fn5+fn5+fictLiAvICAtLSAgICAgfFxuICAg"
    "fCAgICAgIC0tLSAgIC4nICBcXCAgXFwgIHwgIC8gIC8gICcuICAgLS0tICB8XG4g"
    "ICB8ICAgICAgICAgICAvICAnLiAgLi1+fn5+fn4tLiAgLicgIFxcICAgICAgfFxu"
    "ICAgfCAgICAgIC0tICB8ICAtLSAvICAoTykgIChPKSAgXFwgLS0gIHwgIC0tIHxc"
    "biAgIHwgICAgICAgICAgfCAgLS0gfCAgICAgL1xcICAgICB8IC0tICB8ICAgICB8"
    "XG4gICB8ICAgICAgLS0gIHwgICAgIFxcICAgXFxfL1xcXy8gICAvICAgICB8ICAt"
    "LSB8XG4gICB8ICAgICAgICAgICBcXCAgLicgJy0uX19fX19fLi0nICcuICAvICAg"
    "ICAgfFxuICAgfCAgICAgIC0tLSAgICcuICAvICAvICB8ICBcXCAgXFwgIC4nICAg"
    "LS0tICB8XG4gICB8ICAgICAgICAtLSAgLyAnLS5fX19fX19fX19fLi0nIFxcICAt"
    "LSAgICAgfFxuICAgfCAgICAgICAgICAgLyAgIC8gICAgfCAgICB8ICAgIFxcICAg"
    "XFwgICAgICB8XG4gICB8ICAgICAgICAgICAgIFMgVSBQIEUgUiBOIE8gViBBICAg"
    "ICAgICAgICB8XG4gICB8ICAgICAgICAgICAgICAgICAgTCAgSSAgTyAgTiAgICAg"
    "ICAgICAgICB8XG4gICArPT09PT09PT09PT09PT09PT09PT09PT09PT09PT09PT09"
    "PT09PT09PT0rXG4gICAgICAgIH4gQyBPIFMgTSBJIEMgOiAgU1VQRVJOT1ZBIExJ"
    "T04gflxuIl0sIFsiQkxBQ0sgSE9MRSBTRVJQRU5UIiwgIlxuICAgKz09PT09PT09"
    "PT09PT09PT09PT09PT09PT09PT09PT09PT09PT09PT09PT09PT09PT0rXG4gICB8"
    "ICAgICAgICAgLiAgICAqICAgICAgICAuLX5+fn5+fn5+LS4gICAgICAgKiAgICAu"
    "IHxcbiAgIHwgICAgICAgICAgICAuICAgICAgLi1+ICAgLi1+fn5+LS4gIH4tLiAg"
    "ICAgIC4gICAgfFxuICAgfCAgICAgICAqICAgICAgICAgLicgICAuLX4gIC4tLS4g"
    "IH4tLiAnLiAgICAgICAgKiB8XG4gICB8ICAgICAgICAgICAgICAgLyAgICAvICAg"
    "ICggQEAgKSAgICBcXCAgXFwgICAgICAgICAgfFxuICAgfCAgICAgICAgLiAgICAg"
    "fCAgICB8ICAgICAgJy0tJyAgICAgIHwgIHwgICAgIC4gICB8XG4gICB8ICAgICAg"
    "ICAgICAgICB8ICAgICBcXCAgICAuX19fXy4gICAgLyAgIHwgICAgICAgICB8XG4g"
    "ICB8ICAgICAgICogICAgICAgXFwgICAgICctLl9fX19fX19fLi0nICAgLyAgICAg"
    "ICogICB8XG4gICB8ICAgICAgICAgIC4gICAgICcuICAgICAgICB+fn5+ICAgICAg"
    "LicgIH5+fn5+fn4+IHxcbiAgIHwgICAgICAgICAgICAgICAgICAnLS5fXyAgICAg"
    "ICAgX18uLScgICB+fn5+fn5+fj4gfFxuICAgfCAgICAgICAgKiAgICAgICAgICAg"
    "ICAgJ35+fn5+ficgICAgICAgICAgICAgICAqICB8XG4gICB8ICAgICAgICAgIEIg"
    "TCBBIEMgSyAgIEggTyBMIEUgICBTIEUgUiBQIEUgTiBUICAgIHxcbiAgICs9PT09"
    "PT09PT09PT09PT09PT09PT09PT09PT09PT09PT09PT09PT09PT09PT09PT09K1xu"
    "ICAgICAgICB+IEMgTyBTIE0gSSBDIDogIEJMQUNLIEhPTEUgU0VSUEVOVCB+XG4i"
    "XV19"
)
MONSTERS.update(json.loads(base64.b64decode(SECRET).decode()))

TIERS = [
    ("COMMON",    30, "Nice! A common buddy."),
    ("RARE",      24, "*** RARE! ***"),
    ("EPIC",      18, "+++ EPIC!!! +++"),
    ("LEGENDARY", 13, "!!!!! LEGENDARY !!!!!"),
    ("MYTHIC",     5, "@@@@@ MYTHIC @@@@@"),
    ("COSMIC",    10, "*** C O S M I C *** 1 in 10!!! Tell Mr. Ha NOW!"),
]


def big_line():
    print("=" * 52)


def title():
    big_line()
    print(r"""
     __  __           _
    |  \/  |_   _ ___| |_ ___ _ __ _   _
    | |\/| | | | / __| __/ _ \ '__| | | |
    | |  | | |_| \__ \ ||  __/ |  | |_| |
    |_|  |_|\__, |___/\__\___|_|   \__, |
            |___/  E G G   H A T C H|___/
""")
    big_line()
    print("  Each egg has a secret 10-number code.")
    print("  Type the code EXACTLY to crack the egg.")
    print("  Common 30%   Rare 24%   Epic 18%")
    print("  LEGENDARY 13%   MYTHIC 5%   COSMIC 10%")
    big_line()


def roll():
    names = [t[0] for t in TIERS]
    weights = [t[1] for t in TIERS]
    tier = random.choices(names, weights=weights)[0]
    shout = [t[2] for t in TIERS if t[0] == tier][0]
    name, art = random.choice(MONSTERS[tier])
    return tier, shout, name, art


def cosmic_show():
    for stars in ["  .  *  .  *  .", "  *  .  *  .  *  .  *", "  .  *  .  *  .  *  .  *  .  *"]:
        print(stars)
        time.sleep(0.4)
    print("  THE SKY IS OPENING...")
    time.sleep(0.8)


def main():
    title()
    eggs = 0
    collection = []
    while True:
        code = ""
        for i in range(10):
            code = code + str(random.randint(0, 9))
        print(EGG)
        print("  Secret code:", code)
        answer = input("  Type the code (or q to quit): ").strip().replace(" ", "")
        if answer == "q":
            break
        if answer != code:
            print("  Wrong code! The egg rolls away... Try the next egg.")
            continue

        eggs = eggs + 1
        print(CRACK)
        time.sleep(0.6)
        print(BOOM)
        time.sleep(0.6)
        tier, shout, name, art = roll()
        if tier == "COSMIC":
            cosmic_show()
        print("  " + shout)
        print(art)
        print("  Egg", eggs, "hatched:", name, "(" + tier + ")")
        collection.append((tier, name))
        big_line()

    print()
    big_line()
    print("              YOUR MONSTER TEAM")
    big_line()
    if not collection:
        print("  No eggs hatched. Come back and crack some!")
    for tier, name in collection:
        print("   ", tier.ljust(10), name)
    big_line()
    for tier, _, _ in TIERS:
        count = sum(1 for c in collection if c[0] == tier)
        print("   ", tier.ljust(10), "x", count, " " + "#" * (count * 2))
    big_line()
    best = sum(1 for c in collection if c[0] in ("LEGENDARY", "MYTHIC", "COSMIC"))
    print("  Eggs hatched:", eggs, "   Legendary or better:", best)
    big_line()


main()
