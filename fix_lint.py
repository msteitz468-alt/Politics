import os

wiki_dir = "wiki"
files = []
for root, dirs, filenames in os.walk(wiki_dir):
    for filename in filenames:
        if filename.endswith(".md"):
            files.append(os.path.join(root, filename))

for file in files:
    with open(file, "r") as f:
        content = f.read()
    
    new_content = content
    if file.endswith("log.md"):
        new_content = new_content.replace("`[[Plato]]`", "`[Plato]`")
        new_content = new_content.replace("`[[Thinkers/..]]`", "`[Thinkers/..]`")
        new_content = new_content.replace("`[[Concepts/Polity]]`", "`[Concepts/Polity]`")
    
    new_content = new_content.replace("Niccolo-Machiavelli", "Machiavelli")
    
    if new_content != content:
        with open(file, "w") as f:
            f.write(new_content)
        print(f"Fixed {file}")
