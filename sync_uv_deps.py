import re
import subprocess
import tomllib

def normalize(name):
    return re.sub(r"[-_.]+", "-", name).lower()

with open("pyproject.toml", "rb") as f:
    data = tomllib.load(f)

project_deps = data.get("project", {}).get("dependencies", [])

with open("requirements.txt", encoding="utf-8") as f:
    req_deps = {
        normalize(re.split(r"[<>=!~;\[\s]", line.strip(), 1)[0])
        for line in f
        if line.strip() and not line.startswith(("#", "-", "git+"))
    }

to_remove = []

for dep in project_deps:
    name = normalize(re.split(r"[<>=!~;\[\s]", dep, 1)[0])
    if name not in req_deps:
        to_remove.append(name)

if to_remove:
    print("Removing:", ", ".join(to_remove))
    subprocess.run(["uv", "remove", *to_remove], check=True)
else:
    print("Nothing to remove.")