import os

readme_path = r'C:\Users\ishan\Documents\Projects\Awesome-Few-Shot-Learning\README.md'
with open(readme_path, "r", encoding="utf-8") as f:
    content = f.read()

star_history = """
##  🌟 Star History
<div align="center">
<a href="https://www.star-history.com/?repos=ishandutta2007%2FAwesome-Few-Shot-Learning&type=date&legend=bottom-right">
<picture>
<source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=ishandutta2007/Awesome-Few-Shot-Learning&type=date&theme=dark&legend=bottom-right" />
<source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=ishandutta2007/Awesome-Few-Shot-Learning&type=date&legend=bottom-right" />
<img alt="Star History Chart" src="https://api.star-history.com/chart?repos=ishandutta2007/Awesome-Few-Shot-Learning&type=date&legend=bottom-right" />
</picture>
</a>
</div>
"""

if "## 🌟 Star History" in content:
    content = content.replace("## 🌟 Star History", star_history)
else:
    content += "\n" + star_history

with open(readme_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Star History added successfully!")
