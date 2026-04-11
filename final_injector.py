import os
import re

root_dir = r'E:\My Clients\Xixify X DevPify\Fayaz TETON\Volta\'s Spa\spa-demo-website-main'

# Fix the path to correctly handle the apostrophe
root_dir = os.path.join("E:", os.sep, "My Clients", "Xixify X DevPify", "Fayaz TETON", "Volta's Spa", "spa-demo-website-main")

# 1. Header Definitions
root_mega_menu_html = '''
                        <a href="treatments.html">TREATMENTS</a>
                        <!-- Mega Menu -->
                        <div class="mega-menu">
                            <div>
                                <h4>BODY & SPA</h4>
                                <div class="mega-menu-list">
                                    <a href="Treatments service/massage-details.html">Massages</a>
                                    <a href="Treatments service/body-treatments-details.html">Body Treatments</a>
                                    <a href="Treatments service/spa-packages-details.html">Spa Packages</a>
                                </div>
                            </div>
                            <div>
                                <h4>BEAUTY ESTHETICS</h4>
                                <div class="mega-menu-list">
                                    <a href="Treatments service/facial-details.html">Facials</a>
                                    <a href="Treatments service/manicures-pedicures-details.html">Manicures & Pedicures</a>
                                    <a href="Treatments service/tanning-details.html">Tanning</a>
                                </div>
                            </div>
                            <div>
                                <h4>HAIR REMOVAL & BROWS</h4>
                                <div class="mega-menu-list">
                                    <a href="Treatments service/waxing-details.html">Waxing</a>
                                    <a href="Treatments service/facial-threading-details.html">Facial Threading</a>
                                    <a href="Treatments service/brows-lashes-details.html">Brows & Lashes</a>
                                </div>
                            </div>
                        </div>
'''

sub_mega_menu_html = root_mega_menu_html.replace('href="treatments.html"', 'href="../treatments.html" style="color: var(--primary);"').replace('href="Treatments service/', 'href="')

def update_file(file_path, is_subfolder):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Determine paths
    if is_subfolder:
        mega_html = sub_mega_menu_html
        home_href = '../index.html'
        shop_href = '../shop.html'
        about_href = '../about.html'
        blog_href = '../blog.html'
        contact_href = '../contact.html'
    else:
        mega_html = root_mega_menu_html
        home_href = 'index.html'
        shop_href = 'shop.html'
        about_href = 'about.html'
        blog_href = 'blog.html'
        contact_href = 'contact.html'

    # Define the full UL structure to be consistent
    full_nav_links = f'''<ul class="nav-links">
                    <li><a href="{home_href}">HOME</a></li>
                    <li class="has-mega-menu">
                        {mega_html}
                    </li>
                    <li><a href="{shop_href}">SHOP</a></li>
                    <li><a href="{about_href}">ABOUT</a></li>
                    <li><a href="{blog_href}">BLOG</a></li>
                    <li><a href="{contact_href}">CONTACT</a></li>
                </ul>'''

    # Try to find the nav area. 
    # It might be in <nav> or <nav class="nav-links"> or just inside <header>
    # We'll target the <nav> element specifically.
    nav_regex = re.compile(r'<nav[^>]*>.*?</nav>', re.DOTALL)
    
    if nav_regex.search(content):
        new_nav = f'<nav>{full_nav_links}</nav>'
        content = nav_regex.sub(new_nav, content)
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        return True
    return False

# Iterate through all HTML files
for root, dirs, files in os.walk(root_dir):
    if '.git' in dirs: dirs.remove('.git')
    for file in files:
        if file.endswith('.html'):
            file_path = os.path.join(root, file)
            is_sub = 'Treatments service' in root
            if update_file(file_path, is_sub):
                print(f"Updated: {file_path}")
            else:
                print(f"Skipped (No <nav> found): {file_path}")
