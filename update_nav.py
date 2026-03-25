import os
import glob

template_dir = r"c:\Users\moham\OneDrive\Desktop\a114 03\templates"
files = glob.glob(os.path.join(template_dir, '*.html'))

target1 = """<button id="themeToggle" class="btn btn-outline-light me-2" type="button">Toggle Theme</button>
                <a href="/logout/" class="btn btn-outline-light">Logout</a>"""

target2 = """<button id="themeToggle" class="btn btn-outline-light me-2" type="button">Toggle Theme</button>\n                <a href="/logout/" class="btn btn-outline-light\">Logout</a>"""

replacement = """<span class="navbar-text me-3 text-light fw-bold">
                    <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-person-circle me-1" viewBox="0 0 16 16">
                        <path d="M11 6a3 3 0 1 1-6 0 3 3 0 0 1 6 0z"/>
                        <path fill-rule="evenodd" d="M0 8a8 8 0 1 1 16 0A8 8 0 0 1 0 8zm8-7a7 7 0 0 0-5.468 11.37C3.242 11.226 4.805 10 8 10s4.757 1.225 5.468 2.37A7 7 0 0 0 8 1z"/>
                    </svg>
                    {{ request.user.username|default:"Admin" }}
                </span>
                <button id="themeToggle" class="btn btn-outline-light me-2" type="button">Toggle Theme</button>
                <a href="/logout/" class="btn btn-outline-light">Logout</a>"""

for f in files:
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    if "request.user.username" in content:
        continue

    # Attempt replacement
    new_content = content.replace(target1, replacement).replace(target2, replacement)
    
    # If standard block not found, try dynamic indent replacements:
    # We find '<button id="themeToggle"' and just replace the parent block
    if new_content == content:
        import re
        # Find exactly where the button is
        patt = re.compile(r'(<button\s+id="themeToggle"[^>]*>.*?</button>\s*<a\s+href="/logout/"[^>]*>.*?</a>)', re.DOTALL)
        new_content = patt.sub(replacement, content)
        
    with open(f, 'w', encoding='utf-8') as file:
        file.write(new_content)
    print("Updated:", f)

print("Done")
