#!/usr/bin/env python3
"""Build and sign three Shortcuts that call lgctl, into ./build/.

Double-click each .shortcut file to import it. Signing uses your own
Apple ID through the `shortcuts sign` command, so build on your own Mac.
"""
import os
import plistlib
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "build")

ITEMS = [
    ("Monitor Brightness Down", "sh ~/.local/bin/lgctl down"),
    ("Monitor Brightness Up", "sh ~/.local/bin/lgctl up"),
    ("Monitor Switch Mac", "sh ~/.local/bin/lgctl switch"),
]


def workflow(script):
    return {
        "WFWorkflowClientVersion": "2607.0.3",
        "WFWorkflowMinimumClientVersion": 900,
        "WFWorkflowMinimumClientVersionString": "900",
        "WFWorkflowIcon": {"WFWorkflowIconStartColor": 4282601983, "WFWorkflowIconGlyphNumber": 59446},
        "WFWorkflowTypes": ["MenuBar"],
        "WFWorkflowInputContentItemClasses": [],
        "WFWorkflowImportQuestions": [],
        "WFWorkflowHasShortcutInputVariables": False,
        "WFWorkflowActions": [{
            "WFWorkflowActionIdentifier": "is.workflow.actions.runshellscript",
            "WFWorkflowActionParameters": {
                "Script": script,
                "Shell": "/bin/zsh",
                "InputMode": "to stdin",
            },
        }],
    }


def main():
    os.makedirs(OUT, exist_ok=True)
    failed = False
    with tempfile.TemporaryDirectory() as tmp:
        for name, script in ITEMS:
            unsigned = os.path.join(tmp, name + ".shortcut")
            with open(unsigned, "wb") as f:
                plistlib.dump(workflow(script), f, fmt=plistlib.FMT_BINARY)
            signed = os.path.join(OUT, name + ".shortcut")
            r = subprocess.run(
                ["shortcuts", "sign", "--mode", "anyone", "--input", unsigned, "--output", signed],
                capture_output=True, text=True,
            )
            if r.returncode == 0:
                print(f"built: {signed}")
            else:
                failed = True
                print(f"FAILED: {name}: {r.stderr.strip()}", file=sys.stderr)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
