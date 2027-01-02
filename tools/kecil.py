"""the small versions of the drawings, eight on a sheet: hd/kecil/NAME.webp (420 x 280) -> site/art/cg/kN.webp + _kecil.json
   the order never changes (new names go at the end), so a new drawing only touches the last sheet. run: python3 kecil.py"""
import glob, json, os
from PIL import Image
A = '../hd/kecil/'; L = json.load(open('_kecil.json')) if os.path.exists('_kecil.json') else []
ada = sorted(os.path.basename(f)[:-5] for f in glob.glob(A + '*.webp')); assert set(L) <= set(ada), set(L) - set(ada)
L += [n for n in ada if n not in L]; json.dump(L, open('_kecil.json', 'w'), separators=(',', ':'))
for i in range(0, len(L), 8):
    s = Image.new('RGB', (1680, 560), (42, 15, 34))
    for j, n in enumerate(L[i:i + 8]): s.paste(Image.open(f'{A}{n}.webp').convert('RGB').resize((420, 280), Image.LANCZOS), (j % 4 * 420, j // 4 * 280))
    s.save(f'../site/art/cg/k{i // 8}.webp', quality=86, method=6)
print(len(L), 'gambar,', (len(L) + 7) // 8, 'lembar')
