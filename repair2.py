# Targeted repair: replace lines 317-342 with correct content
path = r'c:\Users\acer\portfolio(1)\Baseportfolio.html'
temp = path + '.tmp'

# Lines to replace (0-indexed: 316 to 341, i.e. lines 317-342)
START_LINE = 316   # 0-indexed
END_LINE   = 342   # 0-indexed exclusive

replacement_lines = [
    '  .modal-title-overlay {\n',
    '    position: absolute; bottom: 0; left: 0; right: 0;\n',
    '    background: linear-gradient(transparent, rgba(0,0,0,0.8));\n',
    '    padding: 1.5rem; border-radius: 0 0 8px 8px;\n',
    '    font-family: var(--mono); font-size: 0.8rem; color: var(--neon2);\n',
    '  }\n',
    '</style>\n',
    '</head>\n',
    '<body>\n',
    '\n',
    '<nav>\n',
    '  <div class="nav-logo">ATHUL SAJEEV</div>\n',
    '  <ul class="nav-links">\n',
    '    <li><a href="#home">Home</a></li>\n',
    '    <li><a href="#projects">Projects</a></li>\n',
    '    <li><a href="#achievements">Achievements</a></li>\n',
    '    <li><a href="#certifications">Certifications</a></li>\n',
    '    <li><a href="#contact">Contact</a></li>\n',
    '    <li><a href="admin.html" title="Admin Login" style="opacity: 0.7; color: var(--neon2);">\u2699\ufe0f Admin</a></li>\n',
    '  </ul>\n',
    '</nav>\n',
    '\n',
    '<section class="hero" id="home">\n',
    '  <div class="hero-grid-bg"></div>\n',
    '  <div class="hero-glow"></div>\n',
    '  <div class="hero-glow2"></div>\n',
    '  <div class="hero-inner">\n',
]

with open(path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

print(f"Total lines: {len(lines)}")
print(f"Line {START_LINE+1}: {repr(lines[START_LINE])}")
print(f"Line {END_LINE}:   {repr(lines[END_LINE-1])}")

new_lines = lines[:START_LINE] + replacement_lines + lines[END_LINE:]

with open(temp, 'w', encoding='utf-8') as f:
    f.writelines(new_lines)

import os
os.replace(temp, path)
print(f"Done! New total lines: {len(new_lines)}")
