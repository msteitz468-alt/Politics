import os
import re

wiki_dir = "wiki"
files = []
for root, dirs, filenames in os.walk(wiki_dir):
    for filename in filenames:
        if filename.endswith(".md"):
            files.append(os.path.join(root, filename))

links = {}
for file in files:
    with open(file, "r") as f:
        content = f.read()
        # Find all [[link]] or [[link|alias]]
        matches = re.findall(r'\[\[(.*?)\]\]', content)
        for match in matches:
            link = match.split('|')[0]
            if link not in links:
                links[link] = []
            links[link].append(file)

print("--- Missing Pages ---")
for link, sources in links.items():
    # link is something like Concepts/Justice or just Justice
    if not link.endswith(".md"):
        target = os.path.join(wiki_dir, link + ".md")
    else:
        target = os.path.join(wiki_dir, link)
        
    # Some links might not have folder prefix? If they have folder prefix it's easier.
    if not os.path.exists(target):
        # maybe it's just the filename
        found = False
        for f in files:
            if f.endswith("/" + link + ".md") or f == wiki_dir + "/" + link + ".md":
                found = True
                break
        if not found:
            print(f"Missing: {link} (linked from {len(sources)} files, e.g. {sources[0]})")

print("\n--- Orphaned Pages ---")
# Check if any file is not linked
for file in files:
    # remove wiki/ and .md
    rel_path = os.path.relpath(file, wiki_dir)
    rel_no_ext = os.path.splitext(rel_path)[0]
    
    # Is it in links?
    if rel_no_ext not in links and file != "wiki/index.md" and file != "wiki/log.md":
        print(f"Orphaned: {rel_path}")

