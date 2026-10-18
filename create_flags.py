import os

FLAGS = {}

# 1. Great Britain (en)
FLAGS['gb.svg'] = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 40">
<clipPath id="s"><path d="M0,0 v40 h60 v-40 z"/></clipPath>
<clipPath id="t"><path d="M30,20 L60,40 H0 z M30,20 L60,0 H0 z"/></clipPath>
<g clip-path="url(#s)">
<path d="M0,0 v40 h60 v-40 z" fill="#012169"/>
<path d="M0,0 L60,40 M60,0 L0,40" stroke="#fff" stroke-width="8"/>
<path d="M0,0 L60,40 M60,0 L0,40" clip-path="url(#t)" stroke="#C8102E" stroke-width="4"/>
<path d="M30,0 v40 M0,20 h60" stroke="#fff" stroke-width="12"/>
<path d="M30,0 v40 M0,20 h60" stroke="#C8102E" stroke-width="7"/>
</g>
</svg>'''

# 2. China (zh)
FLAGS['cn.svg'] = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 40">
<rect width="60" height="40" fill="#DE2910"/>
<polygon points="10,5 12.35,12.23 6.1,7.77 13.9,7.77 7.65,12.23" fill="#FFDE00"/>
<polygon points="20,2.5 20.8,4.7 18.7,3.2 21.3,3.2 19.2,4.7" fill="#FFDE00" transform="rotate(23 20 4)"/>
<polygon points="24,6.5 24.8,8.7 22.7,7.2 25.3,7.2 23.2,8.7" fill="#FFDE00" transform="rotate(45 24 8)"/>
<polygon points="24,12.5 24.8,14.7 22.7,13.2 25.3,13.2 23.2,14.7" fill="#FFDE00" transform="rotate(70 24 14)"/>
<polygon points="20,16.5 20.8,18.7 18.7,17.2 21.3,17.2 19.2,18.7" fill="#FFDE00" transform="rotate(20 20 18)"/>
</svg>'''

# 3. Vietnam (vi)
FLAGS['vn.svg'] = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 40">
<rect width="60" height="40" fill="#DA251D"/>
<polygon points="30,8 33.7,19.4 45.7,19.4 36,26.4 39.7,37.8 30,30.8 20.3,37.8 24,26.4 14.3,19.4 26.3,19.4" fill="#FFFF00"/>
</svg>'''

# 4. Germany (de)
FLAGS['de.svg'] = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 40">
<rect width="60" height="13.33" fill="#000000"/>
<rect y="13.33" width="60" height="13.34" fill="#DD0000"/>
<rect y="26.67" width="60" height="13.33" fill="#FFCE00"/>
</svg>'''

# 5. Myanmar (my)
FLAGS['mm.svg'] = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 40">
<rect width="60" height="13.33" fill="#FECB00"/>
<rect y="13.33" width="60" height="13.34" fill="#34B233"/>
<rect y="26.67" width="60" height="13.33" fill="#EA2839"/>
<polygon points="30,6 34.2,18.9 47.7,18.9 36.8,26.9 41,39.8 30,31.8 19,39.8 23.2,26.9 12.3,18.9 25.8,18.9" fill="#FFFFFF"/>
</svg>'''

# 6. Thailand (th)
FLAGS['th.svg'] = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 40">
<rect width="60" height="40" fill="#A51931"/>
<rect y="6.67" width="60" height="26.66" fill="#F4F5F8"/>
<rect y="13.33" width="60" height="13.34" fill="#2D2A4A"/>
</svg>'''

# 7. Sri Lanka (si)
FLAGS['lk.svg'] = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 40">
<rect width="60" height="40" fill="#FFBE29"/>
<rect x="2" y="2" width="56" height="36" fill="#000000" fill-opacity="0.1"/>
<rect x="4" y="4" width="7" height="32" fill="#005A36"/>
<rect x="12" y="4" width="7" height="32" fill="#EB7B11"/>
<rect x="21" y="4" width="35" height="32" fill="#8D153A"/>
<!-- Bo leaves at 4 corners of crimson panel -->
<circle cx="24" cy="7" r="1.8" fill="#FFBE29"/>
<circle cx="53" cy="7" r="1.8" fill="#FFBE29"/>
<circle cx="24" cy="33" r="1.8" fill="#FFBE29"/>
<circle cx="53" cy="33" r="1.8" fill="#FFBE29"/>
<!-- Lion emblem silhouette -->
<path d="M38 14 c2-2 5-1 6 1 c1 2 2 3 4 3 c1 0 1-2 2-2 c1 1 0 3-1 4 c2 1 3 3 2 5 c-1 2-3 3-5 3 c-1 1-1 3-2 3 c-1 0-2-2-3-2 c-1 1-2 2-3 1 c-1-2 1-3 0-5 c-1-1-3-1-3-3 c0-3 2-5 4-6 c1-1 2-1 3-2 z" fill="#FFBE29"/>
<line x1="47" y1="12" x2="52" y2="17" stroke="#FFBE29" stroke-width="1.5"/>
</svg>'''

# 8. Russia (ru)
FLAGS['ru.svg'] = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 40">
<rect width="60" height="13.33" fill="#FFFFFF"/>
<rect y="13.33" width="60" height="13.34" fill="#0039A6"/>
<rect y="26.67" width="60" height="13.33" fill="#D52B1E"/>
</svg>'''

# 9. Cambodia (km)
FLAGS['kh.svg'] = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 40">
<rect width="60" height="40" fill="#032EA6"/>
<rect y="10" width="60" height="20" fill="#E00025"/>
<!-- Angkor Wat silhouette -->
<g fill="#FFFFFF">
<rect x="20" y="24" width="20" height="2"/>
<rect x="22" y="21" width="16" height="3"/>
<polygon points="30,13 28,19 32,19"/>
<polygon points="25,16 23.5,21 26.5,21"/>
<polygon points="35,16 33.5,21 36.5,21"/>
<rect x="24" y="20" width="12" height="4"/>
</g>
</svg>'''

# 10. Nepal (ne)
FLAGS['np.svg'] = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 40">
<path d="M6,2 L34,18 L19,18 L40,38 L6,38 Z" fill="#DC143C" stroke="#003893" stroke-width="2.5" stroke-linejoin="round"/>
<!-- Moon in upper pennant -->
<circle cx="15" cy="13" r="3.5" fill="#FFFFFF"/>
<circle cx="15" cy="11.8" r="2.8" fill="#DC143C"/>
<!-- Sun in lower pennant -->
<circle cx="17" cy="27" r="3.5" fill="#FFFFFF"/>
</svg>'''

# 11. Laos (lo)
FLAGS['la.svg'] = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 40">
<rect width="60" height="40" fill="#CE1126"/>
<rect y="10" width="60" height="20" fill="#002868"/>
<circle cx="30" cy="20" r="7.5" fill="#FFFFFF"/>
</svg>'''

# 12. France (fr)
FLAGS['fr.svg'] = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 40">
<rect width="20" height="40" fill="#002654"/>
<rect x="20" width="20" height="40" fill="#FFFFFF"/>
<rect x="40" width="20" height="40" fill="#ED2939"/>
</svg>'''

# 13. Indonesia (id)
FLAGS['id.svg'] = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 40">
<rect width="60" height="20" fill="#FF0000"/>
<rect y="20" width="60" height="20" fill="#FFFFFF"/>
</svg>'''

# 14. South Korea (ko)
FLAGS['kr.svg'] = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 40">
<rect width="60" height="40" fill="#FFFFFF"/>
<!-- Taegeuk -->
<g transform="rotate(-33.7 30 20)">
<path d="M20,20 A10,10 0 0,0 40,20 A5,5 0 0,1 30,20 A5,5 0 0,0 20,20" fill="#CD2E3A"/>
<path d="M20,20 A10,10 0 0,1 40,20 A5,5 0 0,1 30,20 A5,5 0 0,0 20,20" fill="#0047A0"/>
</g>
<!-- Trigrams in corners -->
<g stroke="#000" stroke-width="1.2">
<line x1="10" y1="8" x2="16" y2="4"/><line x1="12" y1="10" x2="18" y2="6"/><line x1="14" y1="12" x2="20" y2="8"/>
<line x1="44" y1="32" x2="50" y2="28"/><line x1="42" y1="34" x2="48" y2="30"/><line x1="40" y1="36" x2="46" y2="32"/>
<line x1="44" y1="8" x2="50" y2="12"/><line x1="42" y1="6" x2="48" y2="10"/><line x1="40" y1="4" x2="46" y2="8"/>
<line x1="10" y1="32" x2="16" y2="36"/><line x1="12" y1="30" x2="18" y2="34"/><line x1="14" y1="28" x2="20" y2="32"/>
</g>
</svg>'''

# 15. Japan (ja)
FLAGS['jp.svg'] = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 40">
<rect width="60" height="40" fill="#FFFFFF"/>
<circle cx="30" cy="20" r="12" fill="#BC002D"/>
</svg>'''

# 16. India (hi, ta)
FLAGS['in.svg'] = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 40">
<rect width="60" height="13.33" fill="#FF9933"/>
<rect y="13.33" width="60" height="13.34" fill="#FFFFFF"/>
<rect y="26.67" width="60" height="13.33" fill="#138808"/>
<circle cx="30" cy="20" r="5" fill="none" stroke="#000080" stroke-width="0.8"/>
<circle cx="30" cy="20" r="1.2" fill="#000080"/>
<!-- 24 spokes -->
<g stroke="#000080" stroke-width="0.4">
<line x1="30" y1="15" x2="30" y2="25"/>
<line x1="25" y1="20" x2="35" y2="20"/>
<line x1="26.5" y1="16.5" x2="33.5" y2="23.5"/>
<line x1="26.5" y1="23.5" x2="33.5" y2="16.5"/>
<line x1="25.2" y1="18" x2="34.8" y2="22"/>
<line x1="25.2" y1="22" x2="34.8" y2="18"/>
<line x1="28" y1="15.2" x2="32" y2="24.8"/>
<line x1="32" y1="15.2" x2="28" y2="24.8"/>
</g>
</svg>'''

# 17. Portugal (pt)
FLAGS['pt.svg'] = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 40">
<rect width="24" height="40" fill="#046A38"/>
<rect x="24" width="36" height="40" fill="#DA291C"/>
<circle cx="24" cy="20" r="8" fill="#FFC400" stroke="#000" stroke-width="0.5"/>
<rect x="20" y="16" width="8" height="9" rx="2" fill="#FFFFFF" stroke="#DA291C" stroke-width="1.5"/>
<polygon points="24,18 22.5,21 25.5,21" fill="#002B7F"/>
</svg>'''

# 18. Spain (es)
FLAGS['es.svg'] = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 40">
<rect width="60" height="10" fill="#AA151B"/>
<rect y="10" width="60" height="20" fill="#F1BF00"/>
<rect y="30" width="60" height="10" fill="#AA151B"/>
<!-- Coat of arms simplified -->
<g>
<rect x="15" y="15" width="6" height="8" rx="1" fill="#AA151B"/>
<rect x="16" y="16" width="4" height="6" fill="#F1BF00"/>
<circle cx="18" cy="13.5" r="1.5" fill="#AA151B"/>
</g>
</svg>'''

# 19. Bangladesh (bn)
FLAGS['bd.svg'] = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 40">
<rect width="60" height="40" fill="#006A4E"/>
<circle cx="27" cy="20" r="13" fill="#F42A41"/>
</svg>'''

# 20. Tamil (ta) - Use Tamil Nadu / India representation
FLAGS['ta.svg'] = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 40">
<rect width="60" height="13.33" fill="#FF9933"/>
<rect y="13.33" width="60" height="13.34" fill="#FFFFFF"/>
<rect y="26.67" width="60" height="13.33" fill="#138808"/>
<circle cx="30" cy="20" r="5" fill="none" stroke="#000080" stroke-width="0.8"/>
<circle cx="30" cy="20" r="1.2" fill="#000080"/>
<g stroke="#000080" stroke-width="0.4">
<line x1="30" y1="15" x2="30" y2="25"/>
<line x1="25" y1="20" x2="35" y2="20"/>
<line x1="26.5" y1="16.5" x2="33.5" y2="23.5"/>
<line x1="26.5" y1="23.5" x2="33.5" y2="16.5"/>
</g>
</svg>'''

out_dir = '/home/administrator/kumarabhivamsa.org/icons/flags'
for filename, svg in FLAGS.items():
    filepath = os.path.join(out_dir, filename)
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(svg.strip() + '\n')
print(f"Generated {len(FLAGS)} flags.")
