import os

readme_path = r'C:\Users\ishan\Documents\Projects\Awesome-Few-Shot-Learning\README.md'
with open(readme_path, "r", encoding="utf-8") as f:
    content = f.read()

right_badge = '<a href="https://github.com/ishandutta2007"><img alt="GitHub followers" src="https://img.shields.io/github/followers/ishandutta2007?label=Follow" /></a>'
left_badges = '<a href="https://github.com/ishandutta2007/Awesome-Awesome-Awesome"><img src="https://img.shields.io/badge/Awesome-%E2%9C%94-blueviolet?style=flat-square&logo=github" alt="Awesome"/></a><a href="https://discord.gg/jc4xtF58Ve"><img src="https://img.shields.io/badge/Discord-5865F2?style=for-the-badge&logo=discord&logoColor=white" alt="Discord" /></a>'

if left_badges in content:
    content = content.replace(left_badges, left_badges + right_badge)

with open(readme_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Right badge added successfully!")
