import os
from PIL import Image
import math

# --- EXACT FOLDER PATH ---
base_dir = r"G:\Downloads\Whisk Downloads\Selected_Pages"
output_file = os.path.join(base_dir, "index.html")

def get_existing_file(filename_base):
    if os.path.exists(os.path.join(base_dir, f"{filename_base}.png")): return f"{filename_base}.png"
    elif os.path.exists(os.path.join(base_dir, f"{filename_base}.jpg")): return f"{filename_base}.jpg"
    else: return f"{filename_base}.png" 

front_cover = get_existing_file("Front")
back_cover = get_existing_file("Back")

def get_color_distance(rgb1, rgb2):
    return math.sqrt(sum((a - b) ** 2 for a, b in zip(rgb1, rgb2)))

def get_image_palette(image_path, threshold=45):
    try:
        if not os.path.exists(image_path): return ["#cccccc"] 
        img = Image.open(image_path).convert('RGB')
        img = img.resize((100, 100)) 
        colors = img.getcolors(10000)
        colors.sort(key=lambda x: x[0], reverse=True)
        unique_palette_rgb = []
        for count, rgb in colors:
            if rgb[0] > 242 and rgb[1] > 242 and rgb[2] > 242: continue
            is_new_color = True
            for existing_rgb in unique_palette_rgb:
                if get_color_distance(rgb, existing_rgb) < threshold:
                    is_new_color = False
                    break
            if is_new_color: unique_palette_rgb.append(rgb)
            if len(unique_palette_rgb) >= 7: break
        return ['#{:02x}{:02x}{:02x}'.format(*rgb) for rgb in unique_palette_rgb]
    except Exception as e: return ["#FF0000"]

# --- HTML TEMPLATES ---
html_head = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>ZENITH-VECTOR | Super Vroom Vroom Adventure</title>
    <style>
        body {{ background-color: #0f0f0f; margin: 0; display: flex; justify-content: center; align-items: center; height: 100vh; overflow: hidden; }}
        .flip-book {{ width: 1400px; height: 900px; box-shadow: 0 0 100px rgba(0,0,0,1); display: none; }}
        
        .page {{ background-color: #ffffff; overflow: hidden; position: relative; border-left: 1px solid #f0f0f0; }}
        
        .cover-page {{ 
            background: linear-gradient(135deg, #1a1a1a 0%, #0f0f0f 100%);
            display: flex; justify-content: center; align-items: center;
        }}
        .cover-img {{ 
            width: 95%; height: 95%; 
            object-fit: contain; 
            position: relative; 
        }}
        
        .blank-page {{ background-color: #f9f9f9; }}

        /* --- Internal B&W Styling --- */
        .main-img {{ width: 100%; height: 100%; object-fit: contain; position: absolute; top: 5%; left: 0; transform-origin: center; }}
        
        /* Standard Zoom for 42 pages */
        .zoom-standard {{ transform: scale(1.25); }}
        
        /* Special Zoom for Image 43 (The Blimp) */
        .zoom-extra {{ transform: scale(1.6); top: 0; }} /* Increased scale and adjusted top to keep it centered */

        .ref-box {{ position: absolute; top: 30px; right: 30px; width: 240px; height: 170px; border: 4px solid #333; border-radius: 15px; overflow: hidden; box-shadow: 5px 5px 15px rgba(0,0,0,0.3); z-index: 20; background: white; }}
        .ref-img {{ width: 100%; height: 100%; object-fit: contain; }}
        .palette-container {{ position: absolute; bottom: 40px; width: 100%; display: flex; justify-content: center; gap: 15px; z-index: 25; }}
        .color-circle {{ width: 40px; height: 40px; border-radius: 50%; border: 3px solid #333; box-shadow: 3px 3px 8px rgba(0,0,0,0.2); }}
    </style>
</head>
<body>
    <div class="flip-book" id="flipbook">
        <div class="page cover-page" data-density="hard">
            <img src="{front_cover}" class="cover-img" alt="Front Cover" />
        </div>
        <div class="page blank-page" data-density="hard"></div>
"""

html_tail = f"""
        <div class="page">
            <div style="display:flex; flex-direction:column; justify-content:center; align-items:center; height:100%; color:#ccc; font-family:'Arial Rounded MT Bold', sans-serif;">
                <h2 style="font-size:3em; margin:0;">Draw your favorite car!</h2>
                <p style="font-size:100px; margin:20px;">✏️</p>
            </div>
        </div>
        <div class="page blank-page" data-density="hard"></div>
        
        <div class="page cover-page" data-density="hard">
            <img src="{back_cover}" class="cover-img" alt="Back Cover" />
        </div>
    </div>
    <script src="https://cdn.jsdelivr.net/npm/page-flip/dist/js/page-flip.browser.js"></script>
    <script>
        document.addEventListener('DOMContentLoaded', function() {{
            const flipBook = document.getElementById('flipbook');
            flipBook.style.display = 'block';
            const pageFlip = new St.PageFlip(flipBook, {{
                width: 700, height: 900, size: "stretch", 
                showCover: true, 
                maxShadowOpacity: 0.5, mobileScrollSupport: true
            }});
            pageFlip.loadFromHTML(document.querySelectorAll('.page'));
            const flipSound = new Audio('flip.wav');
            pageFlip.on('flip', (e) => {{ flipSound.currentTime = 0; flipSound.play().catch(err => {{}}); }});
        }});
    </script>
</body>
</html>
"""

pages_html = ""
print("Starting HTML Generation...")

smart_image_order = [
    1, 2, 3, 4, 5, 6, 8, 
    7, 35, # The Left-Facing Spread
    9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 
    21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 
    33, 34, 36, 37, 38, 39, 40, 41, 42, 43
]

for i in smart_image_order:
    # Need to check extensions since image 43 is a .jpg while others are .png based on your screenshot
    bw_ext = "jpg" if i == 43 else "png"
    
    bw_html_src = f"Black and White/Image ({i}).{bw_ext}"
    color_html_src = f"Coloured/Image ({i}).png"
    sys_color_path = os.path.join(base_dir, "Coloured", f"Image ({i}).png")
    
    print(f"Processing Page {i}...")
    distinct_colors = get_image_palette(sys_color_path)
    
    palette_html = '<div class="palette-container">'
    for hex_code in distinct_colors:
        palette_html += f'<div class="color-circle" style="background-color: {hex_code};"></div>'
    palette_html += '</div>'
    
    # Apply extra zoom only to image 43
    zoom_class = "zoom-extra" if i == 43 else "zoom-standard"
    
    pages_html += f"""
        <div class="page">
            <div class="ref-box"><img class="ref-img" src="{color_html_src}" /></div>
            <img class="main-img {zoom_class}" src="{bw_html_src}" />
            {palette_html}
        </div>"""

try:
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(html_head + pages_html + html_tail)
    print(f"\n✅ SUCCESS! Image 43 Zoomed. Open index.html.")
except Exception as e:
    print(f"\n❌ Error writing file: {e}")