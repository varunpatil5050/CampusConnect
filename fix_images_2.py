import re

tex_file = '/Users/varunpatil/Desktop/UIUDP/prototype_15.tex'

mapping = {
    r'Screenshot 2026-05-02 at 11.34.46 PM\.png': 'scr_1.png',
    r'Screenshot 2026-05-02 at 11.35.11 PM': 'scr_2.png',
    r'Screenshot 2026-05-02 at 11.36.26 PM': 'scr_3_1.png',
    r'Screenshot 2026-05-02 at 11.46.50 PM': 'scr_3_2.png',
    r'Screenshot 2026-05-02 at 11.47.06 PM': 'scr_3_3.png',
    r'Screenshot 2026-05-02 at 11.36.56 PM': 'scr_4.png',
    r'Screenshot 2026-05-02 at 11.37.10 PM': 'scr_5.png',
    r'Screenshot 2026-05-02 at 11.37.26 PM': 'scr_6_1.png',
    r'Screenshot 2026-05-02 at 11.37.42 PM': 'scr_6_2.png',
    r'Screenshot 2026-05-02 at 11.37.56 PM': 'scr_7.png',
    r'Screenshot 2026-05-02 at 11.38.06 PM': 'scr_8_1.png',
    r'Screenshot 2026-05-02 at 11.38.18 PM': 'scr_8_2.png',
    r'Screenshot 2026-05-02 at 11.39.06 PM': 'scr_9.png',
    r'Screenshot 2026-05-02 at 11.39.33 PM': 'scr_10.png',
    r'Screenshot 2026-05-02 at 11.39.57 PM': 'scr_11.png'
}

with open(tex_file, 'r') as f:
    content = f.read()

for src, dst in mapping.items():
    content = re.sub(src, dst, content)

with open(tex_file, 'w') as f:
    f.write(content)
