#!/usr/bin/env python3
"""Presenter only. Builds sealed/lab.dat from the files in audit_src/.

This folder holds the answers to Labs 1 and 2.
"""
import base64, json, zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
REC = HERE / "audit_src" / "record"
OUT = HERE.parent / "sealed" / "lab.dat"

# Saturation, and saturation with a retrograde term (the form of Gunther's Universal Scalability Law).
SAT = "{xmax} * N / ({k} + N)"
RETRO = "{xmax} * N / ({k} + N * (1 + N / {kr}))"
DRIFT = " * (1 - {decay}) ** t"


def cell(retrograde, drifting):
    clean = RETRO if retrograde else SAT
    return {"clean": clean, "signal": clean + (DRIFT if drifting else ""),
            "facts": {"superlinear": False, "retrograde": retrograde, "background": False, "drift": drifting}}


data = {
    "salt": "phoenix-2026", "noise": 0.03,
    "ranges": {"xmax": [80, 120], "k": [8, 20], "kr": [150, 300], "decay": [0.018, 0.024]},
    "cells": [cell(False, True), cell(True, False), cell(True, True), cell(False, False)],
    "order": [2, 0, 3, 1],
    "audit": {
        "arms": ["paper", "record"],
        "files": {str(p.relative_to(REC)): p.read_text() for p in sorted(REC.rglob("*"))
                  if p.is_file() and p.suffix in {".md", ".py", ".log", ".csv"}},
        "key": json.loads((HERE / "audit_src" / "key.json").read_text()),
    },
}
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_bytes(base64.b85encode(zlib.compress(json.dumps(data).encode(), 9)))
print("wrote", OUT, OUT.stat().st_size, "bytes; files:", *data["audit"]["files"])
