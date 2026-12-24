"""Downloads the fonts that figures.py needs to redraw the figures.

Usage: python get_fonts.py         (saves next to this file, where figures.py looks for them)
       python get_fonts.py FOLDER  (saves somewhere else)

The drawings also need the fonts installed on your computer: open each file and choose Install.
You don't need any of this to open the book's SVG listings in a browser. They load their own fonts.
Every font here is under the SIL Open Font License 1.1.
"""
import sys
from pathlib import Path
from urllib.request import urlopen

GOOGLE = "https://raw.githubusercontent.com/google/fonts/main/ofl/"
# Google Fonts keeps Noto only as variable fonts (all weights in one file). figures.py wants one file per weight,
# so these come from the Noto project itself.
NOTO = "https://raw.githubusercontent.com/notofonts/notofonts.github.io/main/fonts/"
FILES = [GOOGLE + f for f in (
    "lilitaone/LilitaOne-Regular.ttf", "titanone/TitanOne-Regular.ttf",
    "cherrybombone/CherryBombOne-Regular.ttf", "anton/Anton-Regular.ttf",
    "bangers/Bangers-Regular.ttf", "alfaslabone/AlfaSlabOne-Regular.ttf",
    "shrikhand/Shrikhand-Regular.ttf", "yesevaone/YesevaOne-Regular.ttf",
    "abrilfatface/AbrilFatface-Regular.ttf", "limelight/Limelight-Regular.ttf",
    "righteous/Righteous-Regular.ttf", "fugazone/FugazOne-Regular.ttf",
    "paytoneone/PaytoneOne-Regular.ttf", "sniglet/Sniglet-ExtraBold.ttf",
    "varelaround/VarelaRound-Regular.ttf", "pacifico/Pacifico-Regular.ttf",
    "lobster/Lobster-Regular.ttf", "patrickhand/PatrickHand-Regular.ttf",
    "silkscreen/Silkscreen-Bold.ttf", "sharetechmono/ShareTechMono-Regular.ttf",
)] + [NOTO + f for f in (
    "NotoSans/hinted/ttf/NotoSans-Regular.ttf", "NotoSans/hinted/ttf/NotoSans-Bold.ttf",
    "NotoSans/hinted/ttf/NotoSans-Black.ttf", "NotoSerif/hinted/ttf/NotoSerif-Regular.ttf",
    "NotoSansMono/hinted/ttf/NotoSansMono-Regular.ttf",
)]

if __name__ == "__main__":
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent
    out.mkdir(parents=True, exist_ok=True)
    for url in FILES:
        to = out / url.rsplit("/", 1)[1]
        if not to.exists():
            to.write_bytes(urlopen(url, timeout=60).read())
        print("ok", to.name)
