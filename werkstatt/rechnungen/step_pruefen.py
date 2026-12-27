#!/usr/bin/env python3
"""Opens a STEP file with an independent CAD kernel, checks every solid and prints the size. Needs: pip install cadquery-ocp
step_pruefen.py FILE [part parts]; e.g. "0 4" checks the first quarter, so four runs can share the work"""
import sys
from OCP.STEPControl import STEPControl_Reader
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_SOLID
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
from OCP.BRepCheck import BRepCheck_Analyzer
f = sys.argv[1]; k, m = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, 1)
r = STEPControl_Reader(); r.ReadFile(f); r.TransferRoots(); shape = r.OneShape(); add = getattr(BRepBndLib, 'Add_s', None) or BRepBndLib.Add
n = bad = checked = 0; e = TopExp_Explorer(shape, TopAbs_SOLID)
while e.More():
    if n % m == k: checked += 1; bad += not BRepCheck_Analyzer(e.Current()).IsValid()
    n += 1; e.Next()
b = Bnd_Box(); add(shape, b); lo, hi = b.CornerMin(), b.CornerMax()
print(f'part {k + 1}/{m}: {checked} of {n} solids checked, {bad} faulty, box', [round(v) for v in (lo.X(), lo.Y(), lo.Z(), hi.X(), hi.Y(), hi.Z())])
