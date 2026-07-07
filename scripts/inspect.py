"""
Inspect Python details of an TouchDesigner's embedded Python interpreter.

Copy this file's content into a Text DAT and execute it to get the details.
"""

import sys
from importlib.metadata import distributions

print("\nPython executable:")
print(sys.executable)

print("\nPython version:")
print(sys.version)

# Sort distributions alphabetically
dists = distributions()
dists = sorted(dists, key=lambda d: d.name.lower())

print("\nExternal packages:")
for dist in dists:
    name = dist.metadata["Name"]
    version = dist.version
    print(f"{name}=={version}")
