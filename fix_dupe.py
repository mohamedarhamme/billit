import os
import glob

template_dir = r"c:\Users\moham\OneDrive\Desktop\a114 03\templates"
files = glob.glob(os.path.join(template_dir, '*.html'))

duplicate_pattern = """<span class="navbar-text me-3 text-light fw-bold">
                    <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-person-circle me-1" viewBox="0 0 16 16">
                        <path d="M11 6a3 3 0 1 1-6 0 3 3 0 0 1 6 0z"/>
                        <path fill-rule="evenodd" d="M0 8a8 8 0 1 1 16 0A8 8 0 0 1 0 8zm8-7a7 7 0 0 0-5.468 11.37C3.242 11.226 4.805 10 8 10s4.757 1.225 5.468 2.37A7 7 0 0 0 8 1z"/>
                    </svg>
                    {{ request.user.username|default:"Admin" }}
                </span>
                <span class="navbar-text me-3 text-light fw-bold">
                    <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-person-circle me-1" viewBox="0 0 16 16">
                        <path d="M11 6a3 3 0 1 1-6 0 3 3 0 0 1 6 0z"/>
                        <path fill-rule="evenodd" d="M0 8a8 8 0 1 1 16 0A8 8 0 0 1 0 8zm8-7a7 7 0 0 0-5.468 11.37C3.242 11.226 4.805 10 8 10s4.757 1.225 5.468 2.37A7 7 0 0 0 8 1z"/>
                    </svg>
                    {{ request.user.username|default:"Admin" }}
                </span>"""

single_pattern = """<span class="navbar-text me-3 text-light fw-bold">
                    <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-person-circle me-1" viewBox="0 0 16 16">
                        <path d="M11 6a3 3 0 1 1-6 0 3 3 0 0 1 6 0z"/>
                        <path fill-rule="evenodd" d="M0 8a8 8 0 1 1 16 0A8 8 0 0 1 0 8zm8-7a7 7 0 0 0-5.468 11.37C3.242 11.226 4.805 10 8 10s4.757 1.225 5.468 2.37A7 7 0 0 0 8 1z"/>
                    </svg>
                    {{ request.user.username|default:"Admin" }}
                </span>"""

for f in files:
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    if duplicate_pattern in content:
        new_content = content.replace(duplicate_pattern, single_pattern)
        with open(f, 'w', encoding='utf-8') as file:
            file.write(new_content)
        print("Fixed duplicate in:", f)
    else:
        # Check manually if multiple spans with user.username are found
        count = content.count('{{ request.user.username|default:"Admin" }}')
        if count > 1:
            import re
            patt = re.compile(r'(<span class="navbar-text me-3 text-light fw-bold">\s*<svg[^>]*>.*?</svg>\s*\{\{\s*request\.user\.username[^}]*\}\}\s*</span>\s*){2,}', re.DOTALL)
            new_content = patt.sub(single_pattern + '\n', content)
            if new_content != content:
                with open(f, 'w', encoding='utf-8') as file:
                    file.write(new_content)
                print("Regex fixed duplicate in:", f)

print("Done")
