import os

src_dir = r"C:\Users\cedsean\Documents\Python\Web-trial\stitch_st._mary_s_mundika_portal\stitch_st._mary_s_mundika_portal"
dest_dir = r"C:\Users\cedsean\Documents\Python\Web-trial\stitch_st._mary_s_mundika_portal"

files_map = {
    "home_st._mary_s_mundika_high_school/code.html": "index.html",
    "about_us_history/code.html": "about.html",
    "administration_leadership/code.html": "administration.html",
    "academics_performance/code.html": "academics.html",
    "student_life_contact/code.html": "student_life.html"
}

replacements = [
    ('href="#">Home</a>', 'href="index.html">Home</a>'),
    ('href="#">About Us</a>', 'href="about.html">About Us</a>'),
    ('href="#">Administration</a>', 'href="administration.html">Administration</a>'),
    ('href="#">Academics</a>', 'href="academics.html">Academics</a>'),
    ('href="#">Student Life</a>', 'href="student_life.html">Student Life</a>'),
    ('href="#">Contact</a>', 'href="student_life.html#contact">Contact</a>')
]

for src, dest in files_map.items():
    src_path = os.path.join(src_dir, os.path.normpath(src))
    dest_path = os.path.join(dest_dir, dest)
    if os.path.exists(src_path):
        with open(src_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        for old, new in replacements:
            content = content.replace(old, new)
            
        with open(dest_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Processed {src} -> {dest}")
    else:
        print(f"Not found: {src_path}")
