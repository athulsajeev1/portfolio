"""
Fix Baseportfolio.html:
1. Find where the contact section's base64 image starts (the corruption after contact links)
2. Replace everything from that line to end of file with proper closing HTML + modal + script tag
"""
import re

path = r'c:\Users\acer\portfolio(1)\Baseportfolio.html'

with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

# Find the closing of contact-info div and form - we want to keep up to and including </div> after the contact grid
# The corruption is the base64 img tag inside the contact section - find it
marker = '<img src="data:image/png;base64,'
idx = content.rfind(marker)  # find the last occurrence (the corrupted one in contact section)

if idx == -1:
    print("ERROR: could not find base64 img marker")
    exit(1)

# Find the </div></div> that belongs to contact-form and contact-grid, just before this img
# We want everything BEFORE this img tag (line that starts with <img src="data:image/png)
good_content = content[:idx]

# The good_content may or may not end cleanly - we need to check what's there
# Remove an accidental newline if there is one
good_content = good_content.rstrip()

# Now look backwards from marker to find if we need to close any open divs
# The contact section structure ends at </div></div> (closing contact-info, contact-grid, section-inner, section)
# Based on the file: the img was placed INSIDE contact-form div, so we need to close:
# </div> contact-form
# </div> contact-grid  
# </div> section-inner  (if present, but contact doesn't use it)
# </section>

closing = """
      </div>
    </div>
  </div>
</section>

<!-- Snapshot Modal -->
<div id="snapshot-modal" onclick="if(event.target===this)closeSnapshot()">
  <div class="modal-content">
    <button class="modal-close" onclick="closeSnapshot()">&times;</button>
    <img src="" id="modal-img" class="modal-img" alt="Project Snapshot">
  </div>
</div>

<script type="module" src="app.js"></script>
</body>
</html>
"""

new_content = good_content + closing

with open(path, 'w', encoding='utf-8', newline='\n') as f:
    f.write(new_content)

print(f"Done. File size: {len(new_content)} bytes")
# Show the last 500 chars to verify
print("--- Last 400 chars ---")
print(repr(new_content[-400:]))
