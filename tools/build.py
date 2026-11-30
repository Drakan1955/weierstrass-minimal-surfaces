#!/usr/bin/env python3
"""Builds the two zip files in dist/:
   weierstrass_minimal_surfaces-X.Y.Z-extension.zip   for Blender Extensions (manifest at the root)
   weierstrass_minimal_surfaces-X.Y.Z.zip             classic add-on (Install from Disk), folder inside
"""
import os, re, zipfile

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pkg = os.path.join(root, "weierstrass_minimal_surfaces")
manifest = open(os.path.join(pkg, "blender_manifest.toml"), encoding="utf-8").read()
ver = re.search(r'^version\s*=\s*"([^"]+)"', manifest, re.M).group(1)
init = open(os.path.join(pkg, "__init__.py"), encoding="utf-8").read()
m = re.search(r'"version":\s*\((\d+),\s*(\d+),\s*(\d+)\)', init)
assert ".".join(m.groups()) == ver, "version in __init__.py (%s) differs from manifest (%s)" % (".".join(m.groups()), ver)
for banned in ("eval(", "exec(", "_HAS_BPY"):          # what the Blender Extensions review rejects
    for f in os.listdir(pkg):
        if f.endswith(".py"):
            assert banned not in open(os.path.join(pkg, f), encoding="utf-8").read(), "%s found in %s" % (banned, f)

out = os.path.join(root, "dist")
os.makedirs(out, exist_ok=True)
modules = sorted(f for f in os.listdir(pkg) if f.endswith(".py"))
files = modules + ["blender_manifest.toml"]

with zipfile.ZipFile(os.path.join(out, "weierstrass_minimal_surfaces-%s-extension.zip" % ver), "w", zipfile.ZIP_DEFLATED) as z:
    for f in files + ["../LICENSE"]:
        z.write(os.path.join(pkg, f), os.path.basename(f))

with zipfile.ZipFile(os.path.join(out, "weierstrass_minimal_surfaces-%s.zip" % ver), "w", zipfile.ZIP_DEFLATED) as z:
    for f in modules:
        z.write(os.path.join(pkg, f), "weierstrass_minimal_surfaces/" + f)
    z.write(os.path.join(root, "LICENSE"), "weierstrass_minimal_surfaces/LICENSE")
print("built", ver)
