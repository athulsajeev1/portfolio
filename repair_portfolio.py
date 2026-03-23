import os

path = r'c:\Users\acer\portfolio(1)\Baseportfolio.html'
temp_path = r'c:\Users\acer\portfolio(1)\Baseportfolio.html.tmp'

marker1 = '  .modal-close:hover { opacity: 1; }'
marker2 = '    <div class="hero-text">'

print(f"Repairing {path}...")

with open(path, 'r', encoding='utf-8') as f_in, open(temp_path, 'w', encoding='utf-8', newline='\n') as f_out:
    lines = f_in.readlines()
    skip = False
    replaced = False
    for line in lines:
        if marker1 in line and not replaced:
            f_out.write(line)
            # Write the replacement
            f_out.write('  .modal-title-overlay {\n')
            f_out.write('    position: absolute; bottom: 0; left: 0; right: 0;\n')
            f_out.write('    background: linear-gradient(transparent, rgba(0,0,0,0.8));\n')
            f_out.write('    padding: 1.5rem; border-radius: 0 0 8px 8px;\n')
            f_out.write('    font-family: var(--mono); font-size: 0.8rem; color: var(--neon2);\n')
            f_out.write('  }\n')
            f_out.write('</style>\n')
            f_out.write('</head>\n')
            f_out.write('<body>\n\n')
            f_out.write('<nav>\n')
            f_out.write('  <div class="nav-logo">ATHUL SAJEEV</div>\n')
            f_out.write('  <ul class="nav-links">\n')
            f_out.write('    <li><a href="#home">Home</a></li>\n')
            f_out.write('    <li><a href="#projects">Projects</a></li>\n')
            f_out.write('    <li><a href="#achievements">Achievements</a></li>\n')
            f_out.write('    <li><a href="#certifications">Certifications</a></li>\n')
            f_out.write('    <li><a href="#contact">Contact</a></li>\n')
            f_out.write('    <li><a href="admin.html" title="Admin Login" style="opacity: 0.7; color: var(--neon2);">⚙️ Admin</a></li>\n')
            f_out.write('  </ul>\n')
            f_out.write('</nav>\n\n')
            f_out.write('<section class="hero" id="home">\n')
            f_out.write('  <div class="hero-grid-bg"></div>\n')
            f_out.write('  <div class="hero-glow"></div>\n')
            f_out.write('  <div class="hero-glow2"></div>\n')
            f_out.write('  <div class="hero-inner">\n')
            skip = True
            replaced = True
            print("Found marker1, starting skip...")
        elif marker2 in line and skip:
            f_out.write(line)
            skip = False
            print("Found marker2, ending skip.")
        elif not skip:
            f_out.write(line)

if replaced:
    # On Windows, os.replace is safer for atoms
    try:
        os.remove(path)
        os.rename(temp_path, path)
        print("Repair successful.")
    except Exception as e:
        print(f"Error swapping files: {e}")
else:
    print("Marker not found. Repair skipped.")
    os.remove(temp_path)
