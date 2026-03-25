import os
import glob

template_dir = r"c:\Users\moham\OneDrive\Desktop\a114 03\templates"
files = glob.glob(os.path.join(template_dir, '*.html'))

mobile_css = """
<!-- Mobile App Layout Settings -->
<style>
/* Native App-like structure for mobile */
@media (max-width: 991px) {
    body {
        padding-top: 60px !important;
        padding-bottom: 70px !important;
    }
    
    /* Hide the standard top navbar entirely on mobile */
    nav.navbar.navbar-expand-lg {
        display: none !important;
    }
}

.mobile-top-header {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 60px;
    z-index: 1040;
    background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
    box-shadow: 0 2px 10px rgba(0,0,0,0.1);
}

.dark-theme .mobile-top-header {
    background: #0d1933;
    border-bottom: 1px solid rgba(255,255,255,0.1);
}

.mobile-bottom-nav {
    position: fixed;
    bottom: 0;
    left: 0;
    width: 100%;
    height: 65px;
    background: #ffffff;
    box-shadow: 0 -2px 15px rgba(0,0,0,0.05);
    display: flex;
    justify-content: space-around;
    align-items: center;
    z-index: 1040;
}

.dark-theme .mobile-bottom-nav {
    background: #18213a;
    border-top: 1px solid rgba(255,255,255,0.05);
}

.mobile-bottom-nav a {
    color: #6c757d;
    text-decoration: none;
    display: flex;
    flex-direction: column;
    align-items: center;
    font-size: 0.75rem;
    font-weight: 500;
}

.dark-theme .mobile-bottom-nav a {
    color: #8b9eb7;
}

.mobile-bottom-nav a.active {
    color: #007bff;
}

.dark-theme .mobile-bottom-nav a.active {
    color: #4fc3f7;
}

.mobile-bottom-nav a svg {
    margin-bottom: 4px;
}
</style>

<div class="mobile-top-header d-lg-none d-flex justify-content-between align-items-center px-3">
    <h4 class="m-0 text-white fw-bold">BillIt</h4>
    <div>
        <button id="mobileThemeToggle" class="btn btn-sm btn-outline-light me-1" style="border: none;">
            <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" fill="currentColor" class="bi bi-moon-stars" viewBox="0 0 16 16">
              <path d="M6 .278a.768.768 0 0 1 .08.858 7.208 7.208 0 0 0-.878 3.46c0 4.021 3.278 7.277 7.318 7.277.527 0 1.04-.055 1.533-.16a.787.787 0 0 1 .81.316.733.733 0 0 1-.031.893A8.349 8.349 0 0 1 8.344 16C3.734 16 0 12.286 0 7.71 0 4.266 2.114 1.312 5.124.06A.752.752 0 0 1 6 .278z"/>
            </svg>
        </button>
        <a href="/logout/" class="btn btn-sm btn-light text-primary fw-bold">Logout</a>
    </div>
</div>

<div class="mobile-bottom-nav d-lg-none">
    <a href="/" class="{% if request.path == '/' %}active{% endif %}">
        <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" fill="currentColor" class="bi bi-house" viewBox="0 0 16 16"><path d="M8.707 1.5a1 1 0 0 0-1.414 0L.646 8.146a.5.5 0 0 0 .708.708L2 8.207V13.5A1.5 1.5 0 0 0 3.5 15h9a1.5 1.5 0 0 0 1.5-1.5V8.207l.646.647a.5.5 0 0 0 .708-.708L13 5.793V2.5a.5.5 0 0 0-.5-.5h-1a.5.5 0 0 0-.5.5v1.293zM13 7.207V13.5a.5.5 0 0 1-.5.5h-9a.5.5 0 0 1-.5-.5V7.207l5-5z"/></svg>
        Home
    </a>
    <a href="/invoices/create/" class="{% if request.path == '/invoices/create/' %}active{% endif %}">
        <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" fill="currentColor" class="bi bi-plus-circle" viewBox="0 0 16 16"><path d="M8 15A7 7 0 1 1 8 1a7 7 0 0 1 0 14zm0 1A8 8 0 1 0 8 0a8 8 0 0 0 0 16z"/><path d="M8 4a.5.5 0 0 1 .5.5v3h3a.5.5 0 0 1 0 1h-3v3a.5.5 0 0 1-1 0v-3h-3a.5.5 0 0 1 0-1h3v-3A.5.5 0 0 1 8 4z"/></svg>
        New
    </a>
    <a href="/invoices/" class="{% if request.path == '/invoices/' %}active{% endif %}">
        <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" fill="currentColor" class="bi bi-receipt" viewBox="0 0 16 16"><path d="M1.92.506a.5.5 0 0 1 .434.14L3 1.293l.646-.647a.5.5 0 0 1 .708 0L5 1.293..."></path><path d="M1.92.506a.5.5 0 0 1 .434.14L3 1.293l.646-.647a.5.5 0 0 1 .708 0L5 1.293l.646-.647a.5.5 0 0 1 .708 0L7 1.293l.646-.647a.5.5 0 0 1 .708 0L9 1.293l.646-.647a.5.5 0 0 1 .708 0l.646.647.646-.647a.5.5 0 0 1 .708 0l.646.647.646-.647a.5.5 0 0 1 .801.13l.5 1A.5.5 0 0 1 15 2v12a.5.5 0 0 1-.053.224l-.5 1a.5.5 0 0 1-.8.13L13 14.707l-.646.647a.5.5 0 0 1-.708 0L11 14.707l-.646.647a.5.5 0 0 1-.708 0L9 14.707l-.646.647a.5.5 0 0 1-.708 0L7 14.707l-.646.647a.5.5 0 0 1-.708 0L5 14.707l-.646.647a.5.5 0 0 1-.708 0L3 14.707l-.646.647a.5.5 0 0 1-.801-.13l-.5-1A.5.5 0 0 1 1 14V2a.5.5 0 0 1 .053-.224l.5-1a.5.5 0 0 1 .367-.27zm.217 1.338L2 2.118v11.764l.137.274.51-.51a.5.5 0 0 1 .707 0l.646.647.646-.646a.5.5 0 0 1 .708 0l.646.646.646-.646a.5.5 0 0 1 .708 0l.646.646.646-.646a.5.5 0 0 1 .708 0l.646.646.646-.646a.5.5 0 0 1 .708 0l.646.646.646-.646a.5.5 0 0 1 .708 0l.509.509.137-.274V2.118l-.137-.274-.51.51a.5.5 0 0 1-.707 0L12 1.707l-.646.647a.5.5 0 0 1-.708 0L10 1.707l-.646.647a.5.5 0 0 1-.708 0L8 1.707l-.646.647a.5.5 0 0 1-.708 0L6 1.707l-.646.647a.5.5 0 0 1-.708 0L4 1.707l-.646.647a.5.5 0 0 1-.708 0l-.509-.51z"/></svg>
        History
    </a>
    <a href="/products/" class="{% if request.path == '/products/' %}active{% endif %}">
        <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" fill="currentColor" class="bi bi-box-seam" viewBox="0 0 16 16"><path d="M8.186 1.113a.5.5 0 0 0-.372 0L1.846 3.5l2.404.961L10.404 2l-2.218-.887zm3.564 1.426L5.596 5 8 5.961 14.154 3.5l-2.404-.961zm3.25 1.7-6.5 2.6v7.922l6.5-2.6V4.24zM7.5 14.762V6.84l-6.5-2.6v7.922l6.5 2.6zM5.22 8.5h-.001a.5.5 0 0 0-.495.547l.427 4.275a.5.5 0 0 0 .996-.1l-.403-4.025a.5.5 0 0 0-.525-.697zm4.56 0h-.001a.5.5 0 0 0-.525.697l-.403 4.025a.5.5 0 0 0 .996.1l.427-4.275a.5.5 0 0 0-.495-.547z"/></svg>
        Products
    </a>
</div>

<script>
document.addEventListener('DOMContentLoaded', function() {
    const mobileThemeToggle = document.getElementById('mobileThemeToggle');
    if (mobileThemeToggle) {
        mobileThemeToggle.addEventListener('click', function() {
            const body = document.body;
            if (body.classList.contains('dark-theme')) {
                body.classList.remove('dark-theme');
                localStorage.setItem('theme', 'light');
            } else {
                body.classList.add('dark-theme');
                localStorage.setItem('theme', 'dark');
            }
        });
    }
});
</script>
"""

# Ignore login template as it doesn't need navbars
for f in files:
    if 'login.html' in f:
        continue
        
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    if '<!-- Mobile App Layout Settings -->' not in content:
        new_content = content.replace('</body>', mobile_css + '\n</body>')
        with open(f, 'w', encoding='utf-8') as file:
            file.write(new_content)
        print("Injected mobile layout into:", f)
