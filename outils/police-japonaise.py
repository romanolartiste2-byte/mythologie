"""Refait css/titre-jap.woff2 avec tous les signes japonais des données. À relancer quand un kanji est ajouté.
Usage : python3 outils/police-japonaise.py YujiSyuku-Regular.ttf (Google Fonts, licence OFL)."""
import glob, subprocess, sys

txt = ''.join(open(f, encoding='utf-8').read() for f in glob.glob('data/japonaise/*.json') + ['js/mythos/japonaise.js'])
signes = ''.join(sorted({c for c in txt if ord(c) > 0x2E00}))
subprocess.run(['python3', '-m', 'fontTools.subset', sys.argv[1], '--unicodes=U+0020-007E,U+00A0-017F,U+2013-2014,U+2018-201D,U+2022,U+2026', '--text=' + signes, '--flavor=woff2', '--output-file=css/titre-jap.woff2'], check=True)
print(len(signes), 'signes')
