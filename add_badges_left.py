import os

readme_path = r'C:\Users\ishan\Documents\Projects\Awesome-Few-Shot-Learning\README.md'
with open(readme_path, "r", encoding="utf-8") as f:
    content = f.read()

left_badges = '<a href="https://github.com/ishandutta2007/Awesome-Awesome-Awesome"><img src="https://img.shields.io/badge/Awesome-%E2%9C%94-blueviolet?style=flat-square&logo=github" alt="Awesome"/></a><a href="https://discord.gg/jc4xtF58Ve"><img src="https://img.shields.io/badge/Discord-5865F2?style=for-the-badge&logo=discord&logoColor=white" alt="Discord" /></a>\n\n'

seo_text = '<!-- SEO: Few-Shot Learning, FSL, AI, Meta-Learning, Zero-Shot, In-Context Learning, Machine Learning, Deep Learning, Prototypical Networks -->\n'

# insert after banner
if "![Banner](./assets/banner.svg)" in content:
    content = content.replace("![Banner](./assets/banner.svg)", f"![Banner](./assets/banner.svg)\n\n<div align=\"center\">\n{left_badges}</div>\n\n{seo_text}")

with open(readme_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Left badges and SEO added successfully!")
