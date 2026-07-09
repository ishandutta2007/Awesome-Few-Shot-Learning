import os

base_dir = r'C:\Users\ishan\Documents\Projects\Awesome-Few-Shot-Learning'
assets_dir = os.path.join(base_dir, 'assets')
os.makedirs(assets_dir, exist_ok=True)

svg_content = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 200" width="100%" height="200">
  <defs>
    <linearGradient id="grad1" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#833ab4;stop-opacity:1">
        <animate attributeName="stop-color" values="#833ab4; #fd1d1d; #fcb045; #833ab4" dur="4s" repeatCount="indefinite" />
      </stop>
      <stop offset="100%" style="stop-color:#fcb045;stop-opacity:1">
        <animate attributeName="stop-color" values="#fcb045; #833ab4; #fd1d1d; #fcb045" dur="4s" repeatCount="indefinite" />
      </stop>
    </linearGradient>
  </defs>
  <rect width="100%" height="100%" fill="url(#grad1)" rx="15" ry="15" />
  <text x="50%" y="50%" dominant-baseline="middle" text-anchor="middle" font-family="Arial, sans-serif" font-size="48" font-weight="bold" fill="#ffffff">
    Awesome Few-Shot Learning 🚀
  </text>
  <text x="50%" y="75%" dominant-baseline="middle" text-anchor="middle" font-family="Arial, sans-serif" font-size="24" fill="#f0f0f0">
    A Curated Resource Guide
  </text>
</svg>"""

svg_path = os.path.join(assets_dir, 'banner.svg')
with open(svg_path, "w", encoding="utf-8") as f:
    f.write(svg_content)

readme_path = os.path.join(base_dir, 'README.md')
with open(readme_path, "r", encoding="utf-8") as f:
    content = f.read()

# Add Banner
if "![Banner]" not in content:
    content = content.replace("# Awesome-Few-Shot-Learning", "# Awesome-Few-Shot-Learning\n\n![Banner](./assets/banner.svg)")

# Add Emojis
content = content.replace("## Few-Shot Learning", "## 🧠 Few-Shot Learning")
content = content.replace("## 1. The Macro", "## ⏳ 1. The Macro")
content = content.replace("## 2. Core Functional", "## ⚙️ 2. Core Functional")
content = content.replace("## 3. The Episodic", "## 📦 3. The Episodic")
content = content.replace("## 4. Production", "## 🏭 4. Production")
content = content.replace("## 5. Frontier", "## 🚀 5. Frontier")
content = content.replace("## References", "## 📚 References")
content = content.replace("##  Star History", "## 🌟 Star History")

with open(readme_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Banner and Emojis added successfully!")
