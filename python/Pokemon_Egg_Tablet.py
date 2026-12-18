import random
import time
import base64
import json

# ============================================
#   MYSTERY EGG HATCH  -  DELUXE EDITION
#   Crack eggs, collect monsters, find a COSMIC!
# ============================================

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
                        .-.    .-.
                       (   \  /   )
                        '-._\/_.-'
                       .---'||'---.
                      /  o      o  \
                     |     \__/     |
                      '-.________.-'
"""),
        ("PEBBLIT", r"""
                        .-~~~~~~-.
                      .'  .    .  '.
                     /   (o)  (o)   \
                    |  .    __    .  |
                     \     \__/     /
                      '-.________.-'
                        (_)    (_)
"""),
        ("PUFFCHICK", r"""
                          \\|//
                       .-'     '-.
                      /   o   o   \
                    /|      v      |\
                      \           /
                       '-._____.-'
                         _/   \_
"""),
        ("SHROOMIE", r"""
                        .-'~~~'-.
                      .'  o   O  '.
                     /  O   .   o  \
                    '-.___________.-'
                        |  o o  |
                        |  \_/  |
                        '-.___.-'
"""),
        ("DRIPPLE", r"""
                            .
                           / \
                         .'   '.
                        /       \
                       |  o   o  |
                       |   \_/   |
                        '._____.'
"""),
    ],
    "RARE": [
        ("SPARKMOUSE", r"""
                  .-.               .-.
                 (   )  *       *  (   )
                  '-.'-._________.-'.-'
                    /    .     .    \
                 * |    (O)   (O)    | *
                ---|        v        |---
                ---|     \_____/     |---
                    \               /
                     '-._________.-'
                       (_)     (_)
"""),
        ("BUBBLE CRAB", r"""
                         o  O  o
              _    _                 _    _
             ( \  / )               ( \  / )
              \ \/ /                 \ \/ /
               \  /     (O)   (O)     \  /
                ||       |     |       ||
                \\    .--'-----'--.    //
                 \\  /             \  //
                  '-|     \___/     |-'
                     \_____________/
                    / /  /     \  \ \
"""),
        ("EMBER PUP", r"""
                          (   )
                         ) ( ( )
                        ( ) ) ( (
                .--.   .-'-----'-.   .--.
               /    \ /           \ /    \
              |     |/   o     o   \|     |
               \    |       _       |    /
                '--'|      (_)      |'--'
                    \    \_/ \_/    /
                     '-._________.-'
"""),
        ("COTTON BUNNY", r"""
                      .-.       .-.
                     /   \     /   \
                    |  :  |   |  :  |
                     \ :  /   \  : /
                    .-\__/-----\__/-.
                   /                 \
                  |    (o)     (o)    |
                  |  .      w      .  |
                   '-._____________.-'
"""),
        ("PUDDLE FROG", r"""
                    .-.           .-.
                   ( O )---------( O )
                  /                   \
                 |  .               .  |
                 |   '-._________.-'   |
                  \                   /
                 _/'-._____________.-'\_
                (___)               (___)
"""),
    ],
    "EPIC": [
        ("SHADOW CAT", r"""
                 /\                   /\
                /::\                 /::\
               /::::\_______________/::::\
              /:::                     :::\
             |::      .-.       .-.      ::|
             |:      ( | )     ( | )      :|
           ==|:       '-'       '-'       :|==
             |:             v             :|
           ==|::         \_/ \_/         ::|==
              \:::                     :::/
               '-.:::::...........:::::.-'
"""),
        ("FROST OWL", r"""
              *    /\               /\    *
                  /  '-.._______..-'  \
              *  /   .-.         .-.   \  *
                |   ( O )   _   ( O )   |
              * |    '-'   \ /   '-'    | *
                |       v   v   v       |
              *  \    v   v   v   v    /  *
                  \     v   v   v     /
                   '-._____________.-'
                       _/\_   _/\_
"""),
        ("STORM HAWK", r"""
                         .-'''-.
       \\\\\\           /  o o  \           //////
        \\\\\\\\\      |   \v/   |      /////////
         \\\\\\\\\\\\   \       /   ////////////
          '-.______\\\\  '-----'  ////______.-'
                    \\\\ /     \ ////
                     \\\|       |///
                        |       |
                         \_/ \_/
                         /_\ /_\
"""),
        ("JELLY GHOST", r"""
                      .-~~~~~~~~~-.
                    .'   .     .   '.
                   /    (O)   (O)    \
                  |         w         |
                  |  ~  ~  ~  ~  ~  ~  |
                   '-._._._._._._._.-'
                     ( ( (  )  ) ) )
                      ) ) )  ( ( (
                     ( ( (    ) ) )
"""),
        ("IRON BEETLE", r"""
                  \                   /
                   \_               _/
                     \    .---.    /
                      \_.'     '._/
                       /  o   o  \
                      |   \___/   |
                  --=[|-----+-----|]=--
                  --=[|     |     |]=--
                  --=[|     |     |]=--
                       \    |    /
                        '-._|_.-'
"""),
    ],
}

# Legendary, Mythic and COSMIC monsters are hidden. NO PEEKING!
SECRET = (
    "eyJMRUdFTkRBUlkiOiBbWyJUSFVOREVSIEZPWCIsICJcbiAgICAgICAgICAgIC9c"
    "XCAgICAgICAgICAgICAgICAgICAgICAgICAgICAgL1xcXG4gICAgICAgICAgIC8g"
    "IFxcICAgICAgICAgICAgICAgICAgICAgICAgICAgLyAgXFxcbiAgICAgICAgICAv"
    "IC9cXCBcXF9fX19fX19fX19fX19fX19fX19fX19fX18vIC9cXCBcXFxuICAgICAg"
    "ICAgfCAvICBcXC8gICAgICAgICAgICAgICAgICAgICAgICAgXFwvICBcXCB8XG4g"
    "ICAgICAgICB8LyAgICAgICAgIC4tLiAgICAgICAgICAgLi0uICAgICAgICAgXFx8"
    "XG4gICAgICAgICB8ICAgICAgICAgKCBAICkgICAgICAgICAoIEAgKSAgICAgICAg"
    "IHxcbiAgICAgICAgICBcXCAgIC8vICAgICctJyAgICAgICAgICAgJy0nICAgIFxc"
    "XFwgICAvXG4gICAgICAgICAgIFxcICBcXFxcICAgICAgICAgICAgICAgICAgICAg"
    "ICAgIC8vICAvXG4gICAgICAgICAgICBcXCAgLy8gICAgICAgICAgICAgICAgICAg"
    "ICAgIFxcXFwgIC9cbiAgICAgICAgICAgICAnLiAgICAgICAgICAgICAgICAgICAg"
    "ICAgICAgIC4nXG4gICAgICAgICAgICAgICAnLS4gICAgICAgICBfX18gICAgICAg"
    "ICAuLSdcbiAgICAgICAgICAgICAgICAgICctLiAgICAgKF9fXykgICAgIC4tJ1xu"
    "ICAgICAgICAgICAgICAgICAgICAgJy0uICAgXFxfLyAgIC4tJ1xuICAgICAgICAg"
    "ICAgICAgICAgICAgICAnLS5fX19fXy4tJ1xuIl0sIFsiQkxBWkUgUEhPRU5JWCIs"
    "ICJcbiAgICAgICAgICAgICAgICAgICAgICAgICkgXFwgfCAvIChcbiAgICAgICAg"
    "ICAgICAgICAgICAgICAgKCAgXFxcXHwvLyAgKVxuICAgICAgICAgICAgICAgICAg"
    "ICAgICAgXFwgIC4tLiAgL1xuICAgICAgICAgICAgICAgICAgICAgICAgX1xcKG8g"
    "bykvX1xuICAgICAgICAgXFxcXFxcXFxcXFxcXFwnLl9fLi0tJyAgXFwgdiAvICAn"
    "LS0uX18uJy8vLy8vLy9cbiAgICAgICAgICBcXFxcXFxcXFxcXFxcXFxcXFxcXCAg"
    "ICAgICApICggICAgICAgLy8vLy8vLy8vL1xuICAgICAgICAgICAnXFxcXFxcXFxc"
    "XFxcXFxcXFxcXFwuX19fLyAgIFxcX19fLi8vLy8vLy8vLy8nXG4gICAgICAgICAg"
    "ICAgICAgJy0tLS0tLS5cXCAgXFx8LyAgLy4tLS0tLS0nXG4gICAgICAgICAgICAg"
    "ICAgICAgICAgICAgXFwgIHwgIC9cbiAgICAgICAgICAgICAgICAgICAgICAgICAv"
    "KSAgIChcXFxuICAgICAgICAgICAgICAgICAgICAgICAgKCAoL3xcXCkgKVxuICAg"
    "ICAgICAgICAgICAgICAgICAgICAgICkgKSAoIChcbiAgICAgICAgICAgICAgICAg"
    "ICAgICAgIChfKCAgIClfKVxuIl0sIFsiTU9PTiBXT0xGIiwgIlxuICAgICAgICAg"
    "ICAgICBfLi0uXG4gICAgICAgICAgICAuJyAuLScgICAgICAvXFwgICAgICAgICAg"
    "ICAgICAvXFxcbiAgICAgICAgICAgLyAgLyAgICAgICAgLyAgXFxfX19fX19fX19f"
    "X19fLyAgXFxcbiAgICAgICAgICAgfCAgfCAgICAgICAvICAvXFwgICAgICAgICAg"
    "ICAgL1xcICBcXFxuICAgICAgICAgICBcXCAgJy5fICAgIHwgIC8gIFxcICAgICAg"
    "ICAgICAvICBcXCAgfFxuICAgICAgICAgICAgJy0uXyAnLS4gfCAvICAgIC4tLiAg"
    "ICAgLi0uICAgIFxcIHxcbiAgICAgICAgICAgICAgICAnLS0nIHwvICAgICggTyAp"
    "ICAgKCBPICkgICAgXFx8XG4gICAgICAgICAgICAgICAgICAgICB8ICAgICAgJy0n"
    "ICAgICAnLScgICAgICB8XG4gICAgICAgICAgICAgICAgICAgICBcXFxcICAgICAg"
    "ICAgX19fICAgICAgICAgLy9cbiAgICAgICAgICAgICAgICAgICAgICBcXFxcXFwg"
    "ICAgICAoX19fKSAgICAgIC8vL1xuICAgICAgICAgICAgICAgICAgICAgICBcXFxc"
    "XFxcXCAgICAgXFxfLyAgICAgLy8vL1xuICAgICAgICAgICAgICAgICAgICAgICAg"
    "J1xcL1xcL1xcL1xcL1ZcXC9cXC9cXC9cXC8nXG4iXSwgWyJDUllTVEFMIEdPTEVN"
    "IiwgIlxuICAgICAgICAgICAgICAgICAgICAgICAgICAgIC9cXFxuICAgICAgICAg"
    "ICAgICAgICAgICAgICAgICAgLyAgXFxcbiAgICAgICAgICAgICAgICAgICAgICAu"
    "LS0tLyAvXFwgXFwtLS0uXG4gICAgICAgICAgICAgICAgICAgICB8ICAgW09dICBb"
    "T10gICB8XG4gICAgICAgICAgICAgICAgICAgICB8ICAgICBfX19fICAgICB8XG4g"
    "ICAgICAgICAgICAgICAgICAgICAnLS5fX3xfX19ffF9fLi0nXG4gICAgICAgICAg"
    "ICAgICAgIC9cXCAgLi0nLS0tLS0tLS0tLSctLiAgL1xcXG4gICAgICAgICAgICAg"
    "ICAgLyAgXFwvICAgL1xcICAvXFwgIC9cXCAgIFxcLyAgXFxcbiAgICAgICAgICAg"
    "ICAgICBcXCAgL3wgIC8gIFxcLyAgXFwvICBcXCAgfFxcICAvXG4gICAgICAgICAg"
    "ICAgICAgIFxcLyB8ICBcXCAgL1xcICAvXFwgIC8gIHwgXFwvXG4gICAgICAgICAg"
    "ICAgICAgICAgIHwgICBcXC8gIFxcLyAgXFwvICAgfFxuICAgICAgICAgICAgICAg"
    "ICAgICAnLS5fX19fX19fX19fX18uLSdcbiAgICAgICAgICAgICAgICAgICAgIC9f"
    "X1xcICAgICAgICAvX19cXFxuIl0sIFsiQVVST1JBIFNUQUciLCAiXG4gICAgICAg"
    "ICAgICAgfl5+Xn5efl5+Xn5efl5+Xn5efl5+Xn5efl5+Xn5eflxuICAgICAgICAg"
    "ICAgIFxcICB8ICAvICAgICAgICAgICAgICAgICBcXCAgfCAgL1xuICAgICAgICAg"
    "ICAgICBcXCB8IC8gIC8gICAgICAgICAgICAgXFwgIFxcIHwgL1xuICAgICAgICAg"
    "ICAgICAgXFx8LyAgLyAgICAuICAqICAuICAgIFxcICBcXHwvXG4gICAgICAgICAg"
    "ICAgICAgXFwgIC8gICAgICAgICAgICAgICAgIFxcICAvXG4gICAgICAgICAgICAg"
    "ICAgIFxcL19fICAgICAgICAgICAgICAgX19cXC9cbiAgICAgICAgICAgICAgIC4t"
    "LS4gIFxcICAgX19fX19fXyAgIC8gIC4tLS5cbiAgICAgICAgICAgICAgICctLiAn"
    "LS5cXC4nICAgICAgICcuLy4tJyAuLSdcbiAgICAgICAgICAgICAgICAgICAgICAv"
    "ICBvICAgICBvICBcXFxuICAgICAgICAgICAgICAgICAgICAgfCAgICAgICAgICAg"
    "ICB8XG4gICAgICAgICAgICAgICAgICAgICAgXFwgICAgIF8gICAgIC9cbiAgICAg"
    "ICAgICAgICAgICAgICAgICAgXFwgICAoXykgICAvXG4gICAgICAgICAgICAgICAg"
    "ICAgICAgICAnLl9fX19fLidcbiJdLCBbIlRJREUgS1JBS0VOIiwgIlxuICAgICAg"
    "ICAgICAgICAgICAgICAgICAuLX5+fn5+fn5+LS5cbiAgICAgICAgICAgICAgICAg"
    "ICAgIC4nICAgICAgICAgICAgJy5cbiAgICAgICAgICAgICAgICAgICAgLyAgIC4t"
    "LiAgICAuLS4gICBcXFxuICAgICAgICAgICAgICAgICAgIHwgICAoIEAgKSAgKCBA"
    "ICkgICB8XG4gICAgICAgICAgICAgICAgICAgfCAgICAnLScgICAgJy0nICAgIHxc"
    "biAgICAgICAgICAgICAgICAgICAgXFwgICAgICBcXF9fLyAgICAgIC9cbiAgICAg"
    "ICAgICAgICAgICAgICAgICctLiAgICAgICAgICAuLSdcbiAgICAgICAgICAgICAg"
    "ICAgLi0uICAuLSctLl9fX18uLSctLiAgLi0uXG4gICAgICAgICAgICAgICAgKCAg"
    "ICkvICAvICAvICBcXCAgXFwgIFxcKCAgIClcbiAgICAgICAgICAgICAgICAgJy0n"
    "LyAgLyAgLyAgICBcXCAgXFwgIFxcJy0nXG4gICAgICAgICAgICAgICAgICAgKCAg"
    "KCAgKCAgICAgICkgICkgIClcbiAgICAgICAgICAgICAgICAgICAgXFwgIFxcICBc"
    "XCAgICAvICAvICAvXG4gICAgICAgICAgICAgICAgICAgIC4pICApICApICAoICAo"
    "ICAoLlxuICAgICAgICAgICAgICAgICAgIChfXy4nIChfKSAgKF8pICcuX18pXG4i"
    "XV0sICJNWVRISUMiOiBbWyJWT0lEIFRJVEFOIiwgIlxuICAgICAgICAgICAgICAg"
    "ICAgICAvXFwgICAgICAvXFwgICAgICAvXFxcbiAgICAgICAgICAgICAgICAgICAv"
    "ICBcXCAgICAvICBcXCAgICAvICBcXFxuICAgICAgICAgICAgICAgICAgLyAgICBc"
    "XCAgLyAgICBcXCAgLyAgICBcXFxuICAgICAgICAgICAgICAgIC4nPT09PT09XFwv"
    "PT09PT09XFwvPT09PT09Jy5cbiAgICAgICAgICAgICAgIC8gICAgICAgICAgICAg"
    "ICAgICAgICAgICAgIFxcXG4gICAgICAgICAgICAgIHwgICAgIC4tLS4gICAgICAg"
    "ICAgLi0tLiAgICAgfFxuICAgICAgICAgICAgICB8ICAgICggQEAgKSAgICAgICAg"
    "KCBAQCApICAgIHxcbiAgICAgICAgICAgICAgfCAgICAgJy0tJyAgICAvXFwgICAg"
    "Jy0tJyAgICAgfFxuICAgICAgICAgICAgICAgXFwgICAgICAgICAgICctLScgICAg"
    "ICAgICAgIC9cbiAgICAgICAgICAgICAgICAnLiAgICAgXFxfX19fX19fX19fLyAg"
    "ICAgLidcbiAgICAgICAgICAgKiAgLi0nICctLl9fX19fX19fX19fX19fX18uLScg"
    "Jy0uICAqXG4gICAgICAgICAgICAgLyAgICogICAgLiAgICAqICAqICAgIC4gICAg"
    "KiAgIFxcXG4gICAgICAgICAgICAvICAuICAgICogICAgLiAgICAgIC4gICAgKiAg"
    "ICAuICBcXFxuICAgICAgICAgICAvICAgIC4gICAgKiAgICAuICAgIC4gICAgKiAg"
    "ICAuICAgIFxcXG4gICAgICAgICAgJ35+fn5+fn5+fn5+fn5+fn5+fn5+fn5+fn5+"
    "fn5+fn5+fn5+fidcbiJdLCBbIlNUQVIgR1VBUkRJQU4iLCAiXG4gICAgICAgICAg"
    "ICAgICAgICAgKiAgICAgICAgLiAgICAgICAgKlxuICAgICAgICAgICAgICAgICAg"
    "ICAgICAgICAgLyBcXFxuICAgICAgICAgICAgICAgLiAgICAgICAgICAvICAgXFwg"
    "ICAgICAgICAgLlxuICAgICAgICAgICAqICAgICAgICAgICAgIC8gICAgIFxcICAg"
    "ICAgICAgICAgICpcbiAgICAgICAgICBfX19fX19fX19fX19fXy8gICAgICAgXFxf"
    "X19fX19fX19fX19fX1xuICAgICAgICAgICctLl8gICAgICAgICAgICAgICAgICAg"
    "ICAgICAgICAgIF8uLSdcbiAgICAgICAgICAgICAgJy0uXyAgIChPKSAgICAgICAg"
    "IChPKSAgIF8uLSdcbiAgICAgICAgICAgICAgICAgICcuICAgICAgXFxfX18vICAg"
    "ICAgLidcbiAgICAgICAgICAgICAgICAgIC8gICAgICAgICAgICAgICAgICAgXFxc"
    "biAgICAgICAgICAgICAgICAgLyAgICAgICAgIC4tLiAgICAgICAgIFxcXG4gICAg"
    "ICAgICAgICAgICAgLyAgICAgICAuLScgICAnLS4gICAgICAgXFxcbiAgICAgICAg"
    "ICAgICAgIC8gICAgIC4tJyAgICAgICAgICctLiAgICAgXFxcbiAgICAgICAgICAg"
    "ICAgL19fLi0nICAgICAgICAgICAgICAgICAnLS5fX1xcXG4iXSwgWyJDRUxFU1RJ"
    "QUwgV0hBTEUiLCAiXG4gICAgICAgICAgICAqICAgICAgLiAgICAgICAgKiAgICAg"
    "ICAuICAgICAgKlxuICAgICAgICAgICAgICAgICAgICAgIC4gIDogIC5cbiAgICAg"
    "ICAgICAgICAgICAgICAgICAgJy46LidcbiAgICAgICAgICAgIC4tfn5+fn5+fn5+"
    "fn5+On5+fn5+fn4tLlxuICAgICAgICAgLi0nICAgKiAgICAgLiAgICAgICAqICAg"
    "ICAgJy0uICAgICAgICAgIF9fXG4gICAgICAgLicgICAgLiAgIChPKSAgICAuICAg"
    "ICAgKiAgICAgICAnLiAgICAgIC4nICAvXG4gICAgICAvICAgKiAgICAgICAgICAu"
    "ICAgICAgKiAgICAgLiAgICAgICctLi4tJyAgLidcbiAgICAgfCAgLiAgICBfX18g"
    "ICAgICAgKiAgICAgIC4gICAgICAqICAgICAuICAgLidcbiAgICAgfCAgICAuICBc"
    "XF9fLyAgLiAgICAgICogICAgICAgLiAgICAgICBfLicgICcuXG4gICAgICBcXCAg"
    "KiAgICAgICAgIC4gICAgKiAgICAgLiAgICAgIF8uLScgICAnLiAgIFxcXG4gICAg"
    "ICAgJy0uX19fX19fX19fX19fX19fX19fX19fLi4tLScgICAgICAgICAgJy1fX1xc"
    "XG4iXV0sICJDT1NNSUMiOiBbWyJTVVBFUk5PVkEgTElPTiIsICJcbiAgLip+Kn4q"
    "fip+Kn4qfip+Kn4qfip+Kn4qfip+Kn4qfip+Kn4qfip+Kn4qfip+Kn4qfip+Kn4q"
    "LlxuICB8ICAgICAgICAgICAgICAgICAgICAgICAgICB8ICAgICAgICAgICAgICAg"
    "ICAgICAgICAgICB8XG4gIHwgICAgICAgICAgICAgICBcXCAgICAgXFwgICAgfCAg"
    "ICAvICAgICAvICAgICAgICAgICAgICAgfFxuICB8ICAgICAgICAgIC4gICAgIFxc"
    "ICAuLSd+fn5+fn5+fn4nLS4gIC8gICAgIC4gICAgICAgICAgfFxuICB8ICAgICAg"
    "ICAgICAgIC4tJ34gXFwgIFxcICAgIHwgICAgLyAgLyB+Jy0uICAgICAgICAgICAg"
    "IHxcbiAgfCAgICAgICAtLSAgLicgIH4gLi1+fn5+fn5+fn5+fn5+fn4tLiB+ICAn"
    "LiAgLS0gICAgICAgfFxuICB8ICAgICAtLS0gIC8gfiAgLicgICAgICAgICAgICAg"
    "ICAgICAgJy4gIH4gXFwgIC0tLSAgICAgfFxuICB8ICAgICAgICAgfCB+ICAvICAg"
    "ICAuLS4gICAgICAgLi0uICAgICBcXCAgfiB8ICAgICAgICAgfFxuICB8ICAgIC0t"
    "LS0gfCB+IHwgICAgICggQCApICAgICAoIEAgKSAgICAgfCB+IHwgLS0tLSAgICB8"
    "XG4gIHwgICAgICAgICB8IH4gfCAgICAgICctJyAgICAgICAnLScgICAgICB8IH4g"
    "fCAgICAgICAgIHxcbiAgfCAgICAgLS0tICBcXCB+IFxcICAgICAgICAgXFxfX18v"
    "ICAgICAgICAgLyB+IC8gIC0tLSAgICAgfFxuICB8ICAgICAgIC0tICAnLiB+Jy4g"
    "ICAgICAgIFxcXy8gICAgICAgIC4nfiAuJyAgLS0gICAgICAgfFxuICB8ICAgICAg"
    "ICAgICAgICctLn4nLS4gICBcXF9ffF9fLyAgIC4tJ34uLScgICAgICAgICAgICAg"
    "fFxuICB8ICAgICAgICAgIC4gICAgJy0ufn4nLS5fX19fX19fLi0nfn4uLScgICAg"
    "LiAgICAgICAgICB8XG4gIHwgICAgICAgICAgICAgIC8gICAnLS4uX19fX19fX19f"
    "Li4tJyAgIFxcICAgICAgICAgICAgICB8XG4gIHwgICAgICAgICAgICAgICAgICAg"
    "IC8gICAgIHwgICAgIFxcICAgICAgICAgICAgICAgICAgICB8XG4gIHwgICAgICAg"
    "ICAgKiAgUyBVIFAgRSBSIE4gTyBWIEEgICBMIEkgTyBOICAqICAgICAgICAgIHxc"
    "biAgJyp+Kn4qfip+Kn4qfip+Kn4qfip+Kn4qfip+Kn4qfip+Kn4qfip+Kn4qfip+"
    "Kn4qfip+Kn4qJ1xuIl0sIFsiTkVCVUxBIFFVRUVOIiwgIlxuICAuKn4qfip+Kn4q"
    "fip+Kn4qfip+Kn4qfip+Kn4qfip+Kn4qfip+Kn4qfip+Kn4qfip+Kn4qfiouXG4g"
    "IHwgICAgICAgICAgICAgICAgKEApICAgICAgICAgICAgICAgKEApICAgICAgICAg"
    "ICAgICAgIHxcbiAgfCAgICAgICAgICAgICAgICAgIFxcICAgIF8vXFwqL1xcXyAg"
    "ICAvICAgICAgICAgICAgICAgICAgfFxuICB8ICAgIC4tfn5+fn5+fn4tLiAgIFxc"
    "ICAvICAgICAgIFxcICAvICAgLi1+fn5+fn5+fi0uICAgIHxcbiAgfCAgLicgICog"
    "ICAgLiAgICctLiAgXFx8ICBvICAgbyAgfC8gIC4tJyAgIC4gICAgKiAgJy4gIHxc"
    "biAgfCAvICAgLiAgIC4tLiAgKiAgICctLnwgICAgdiAgICB8Li0nICAgKiAgLi0u"
    "ICAgLiAgIFxcIHxcbiAgfCB8ICAqICAgKCBAICkgICAuICAgIFxcICAgXFxfLyAg"
    "IC8gICAgLiAgICggQCApICAgKiAgfCB8XG4gIHwgfCAgIC4gICAnLScgICogICAu"
    "ICAgJy0uX19fLi0nICAgLiAgICogICctJyAgIC4gICB8IHxcbiAgfCAgXFwgICAq"
    "ICAgIC4gICAgLiAgICAgLi0nKDopJy0uICAgICAuICAgIC4gICAgKiAgIC8gIHxc"
    "biAgfCAgICctLl9fXy4tLX5+ficgICAuJyAgICAoOikgICAgJy4gICAnfn5+LS0u"
    "X19fLi0nICAgfFxuICB8ICAgICAgICAvICAgKiAgIC4tJyAgICAgICg6KSAgICAg"
    "ICctLiAgICogICBcXCAgICAgICAgfFxuICB8ICAgICAgIHwgIC4gICAuJyAgICAg"
    "ICAgICBWICAgICAgICAgICcuICAgLiAgfCAgICAgICB8XG4gIHwgICAgICAgIFxc"
    "ICAqLi0nICAgICAgICAgICAgICAgICAgICAgICAnLS4qICAvICAgICAgICB8XG4g"
    "IHwgICAgICAgICAnLScgICAgICAgICAgICAgICAgICAgICAgICAgICAgICctJyAg"
    "ICAgICAgIHxcbiAgfCAgICAgICAgICAgICogIE4gRSBCIFUgTCBBICAgUSBVIEUg"
    "RSBOICAqICAgICAgICAgICAgfFxuICAnKn4qfip+Kn4qfip+Kn4qfip+Kn4qfip+"
    "Kn4qfip+Kn4qfip+Kn4qfip+Kn4qfip+Kn4qfionXG4iXSwgWyJHQUxBWFkgVE9S"
    "VE9JU0UiLCAiXG4gIC4qfip+Kn4qfip+Kn4qfip+Kn4qfip+Kn4qfip+Kn4qfip+"
    "Kn4qfip+Kn4qfip+Kn4qfip+Ki5cbiAgfCAgICAgICAgICAgICAgICAgIC4tfn5+"
    "fn5+fn5+fn5+fi0uICAgICAgICAgICAgICAgICAgfFxuICB8ICAgICAgICAgICAg"
    "IC4tfn4nICAgKiAgICAuICAgICogICAnfn4tLiAgICAgICAgICAgICB8XG4gIHwg"
    "ICAgICAgICAgIC4nICAgIC4gICAgIC4tLX4tLS4gICAgIC4gICAgJy4gICAgICAg"
    "ICAgIHxcbiAgfCAgICAgICAgIC4nICAgKiAgIC09PT06KD09PT09KTo9PT0tICAg"
    "KiAgICcuICAgICAgICAgfFxuICB8ICAgICAgICAvICAgIC4gICAgICAgICAnLS1f"
    "LS0nICAgICAgICAgLiAgICBcXCAgICAgICAgfFxuICB8ICAgICAgIC8gICogICAg"
    "IC4gICAgKiAgICAuICAgICogICAgLiAgICAgKiAgXFwgICAgICAgfFxuICB8ICAg"
    "ICAgfCAgIC4gICAqICAgLiAgICAqICAgICAqICAgIC4gICAqICAgLiAgIHwgICAg"
    "ICB8XG4gIHwgICAgICB8fn5+fn5+fn5+fn5+fn5+fn5+fn5+fn5+fn5+fn5+fn5+"
    "fn5+fn5+fCAgICAgIHxcbiAgfCAgICAgICBcXF9fXy4tLS0tLl9fXyAgIC4tLS0t"
    "LS4gICBfX18uLS0tLS5fX18vICAgICAgIHxcbiAgfCAgICAgICAgICAgfCAgICB8"
    "ICAgXFwgLyBvICAgbyBcXCAvICAgfCAgICB8ICAgICAgICAgICB8XG4gIHwgICAg"
    "ICAgICAgIHxfX19ffCAgICB8ICAgIHYgICAgfCAgICB8X19fX3wgICAgICAgICAg"
    "IHxcbiAgfCAgICAgICAgICAgICAgICAgICAgICBcXCAgXFxfLyAgLyAgICAgICAg"
    "ICAgICAgICAgICAgICB8XG4gIHwgICAgICAgICAgICAgICAgICAgICAgICctLi4u"
    "LScgICAgICAgICAgICAgICAgICAgICAgIHxcbiAgfCAgICAgICAgICogIEcgQSBM"
    "IEEgWCBZICAgVCBPIFIgVCBPIEkgUyBFICAqICAgICAgICAgfFxuICAnKn4qfip+"
    "Kn4qfip+Kn4qfip+Kn4qfip+Kn4qfip+Kn4qfip+Kn4qfip+Kn4qfip+Kn4qfion"
    "XG4iXV19"
)
MONSTERS.update(json.loads(base64.b64decode(SECRET).decode()))

TIERS = [
    ("COMMON",    32, "Nice! A common buddy."),
    ("RARE",      26, "*** RARE! ***"),
    ("EPIC",      20, "+++ EPIC!!! +++"),
    ("LEGENDARY", 12, "!!!!! LEGENDARY !!!!!"),
    ("MYTHIC",     5, "@@@@@ MYTHIC @@@@@"),
    ("COSMIC",     5, "*** C O S M I C *** 1 in 20!!! Tell Mr. Ha NOW!"),
]

# ---------- special effects (just print + sleep!) ----------

BURST_1 = r"""
                         .  *  .
                       *  \ | /  *
                      -- -( O )- --
                       *  / | \  *
                         '  *  '
"""

BURST_2 = r"""
                    .   *   .   *   .
               *     \    \ | /    /     *
             .    -- *  .  \|/  .  * --    .
           -- -- -- --  ( ( O ) )  -- -- -- --
             '    -- *  '  /|\  '  * --    '
               *     /    / | \    \     *
                    '   *   '   *   '
"""

BURST_3 = r"""
   *    .    *    .    *    .    *    .    *    .    *
      .    \     \       \  |  /       /     /    .
    *   .    \  *   .     \ | /     .   *  /    .   *
 - - - - -- -- *  ---    (  *  )    ---  * -- -- - - - -
    *   '    /  *   '     / | \     '   *  \    '   *
      '    /     /       /  |  \       \     \    '
   *    '    *    '    *    '    *    '    *    '    *
"""

MINI_EGG = [
    " .-~-. ",
    "/ * * \\",
    "\\ * * /",
    " '-.-' ",
]

STARFIELD = [
    "                             *",
    "                       .     *     .",
    "              *   .    *    .    *    .   *",
    "    .   *   .   *   .   *   .   *   .   *   .   *   .",
    "  *   .   *   .   *   .   *   .   *   .   *   .   *   .  *",
]


def reveal(art, delay):
    for line in art.strip("\n").split("\n"):
        print(line)
        time.sleep(delay)


def golden_burst():
    print("  The egg glows GOLD...")
    time.sleep(0.35)
    for frame in [BURST_1, BURST_2, BURST_3]:
        print(frame)
        time.sleep(0.25)


def sparkle_banner(name):
    print("  *.*.*.*.*.*.*.*.*.*.*.*.*.*.*.*.*.*.*.*.*.*.*.*.*.*.*")
    print("   ✨  L E G E N D A R Y  ✨   " + name)
    print("  *.*.*.*.*.*.*.*.*.*.*.*.*.*.*.*.*.*.*.*.*.*.*.*.*.*.*")


def shimmer():
    print("  The air begins to shimmer...")
    time.sleep(0.3)
    print("   ~ . ~ * ~ . ~ * ~ . ~ * ~ . ~ * ~ . ~ * ~ . ~ * ~")
    time.sleep(0.25)
    print("   * ~ . ~ * ~ . ~ * ~ . ~ * ~ . ~ * ~ . ~ * ~ . ~ *")
    time.sleep(0.25)


def cosmic_glow():
    print("  The egg is glowing... it starts to SHAKE!")
    time.sleep(0.4)
    for spaces in [22, 27, 18, 29, 24]:
        print()
        for line in MINI_EGG:
            print((" " * spaces + line).rstrip())
        time.sleep(0.12)


def cosmic_sky():
    for n in [3, 2, 1]:
        print("                   . . .   " + str(n) + "   . . .")
        time.sleep(0.4)
    for row in STARFIELD:
        print(row)
        time.sleep(0.15)
    print()
    print("          T H E   S K Y   I S   O P E N I N G . . .")
    print()
    time.sleep(0.45)


def shooting_star_banner(name):
    print()
    print("   *  .  ~~~~~~~~~~~~~~~~~~~~~~~=====>>>  🌠")
    time.sleep(0.15)
    print("      🌌  C O S M I C   M O N S T E R :  " + name)
    time.sleep(0.15)
    print("   🌠  <<<=====~~~~~~~~~~~~~~~~~~~~~~~  .  *")


# ---------- the game ----------

def big_line():
    print("=" * 56)


def title():
    big_line()
    print(r"""
     __  __           _
    |  \/  |_   _ ___| |_ ___ _ __ _   _
    | |\/| | | | / __| __/ _ \ '__| | | |
    | |  | | |_| \__ \ ||  __/ |  | |_| |
    |_|  |_|\__, |___/\__\___|_|   \__, |
            |___/  E G G   H A T C H|___/
              ~ D E L U X E ~
""")
    big_line()
    print("  Each egg has a secret 10-number code.")
    print("  Type the code EXACTLY to crack the egg.")
    print("  Monsters: Common, Rare, Epic, LEGENDARY,")
    print("  MYTHIC and the super rare COSMIC!")
    big_line()
    odds = [t[0].title() + " " + str(t[1]) + "%" for t in TIERS]
    print("  ODDS:  " + "   ".join(odds[:3]))
    print("         " + "   ".join(odds[3:]))
    big_line()


def roll():
    names = [t[0] for t in TIERS]
    weights = [t[1] for t in TIERS]
    tier = random.choices(names, weights=weights)[0]
    shout = [t[2] for t in TIERS if t[0] == tier][0]
    name, art = random.choice(MONSTERS[tier])
    return tier, shout, name, art


def hatch(tier, shout, name, art):
    if tier == "COSMIC":
        cosmic_glow()
    print(CRACK)
    time.sleep(0.5)
    print(BOOM)
    time.sleep(0.5)
    if tier == "COSMIC":
        cosmic_sky()
        print("  " + shout)
        reveal(art, 0.05)
        shooting_star_banner(name)
    elif tier == "LEGENDARY":
        golden_burst()
        print("  " + shout)
        reveal(art, 0.06)
        sparkle_banner(name)
    elif tier == "MYTHIC":
        shimmer()
        print("  " + shout)
        reveal(art, 0.06)
    else:
        print("  " + shout)
        print(art)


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
        if eggs >= 5:
            break
        print("  Cracking the code...")
        time.sleep(1.5)
        answer = code
        if answer.lower() == "q":
            break
        if answer != code:
            print("  Wrong code! The egg rolls away... Try the next egg.")
            continue

        eggs = eggs + 1
        tier, shout, name, art = roll()
        hatch(tier, shout, name, art)
        print()
        print("  Egg", eggs, "hatched:", name, "(" + tier + ")")
        collection.append((tier, name))
        big_line()

    print()
    big_line()
    print("                  YOUR MONSTER TEAM")
    big_line()
    if not collection:
        print("  No eggs hatched. Come back and crack some!")
    for tier, name in collection:
        print("   ", tier.ljust(10), name)
    big_line()
    for tier, _, _ in TIERS:
        count = sum(1 for c in collection if c[0] == tier)
        print("   ", tier.ljust(10), "x", count, " " + "#" * min(count * 2, 36))
    big_line()
    best = sum(1 for c in collection if c[0] in ("LEGENDARY", "MYTHIC", "COSMIC"))
    print("  Eggs hatched:", eggs, "   Legendary or better:", best)
    big_line()


main()
