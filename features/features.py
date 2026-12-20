#!/usr/bin/python
# make a table with what features are enabled on what camera
import os, sys, string, re
import subprocess
import csv

def run(cmd):
    return subprocess.getoutput(cmd)

cams = []

for c in os.listdir("../platform"):
    if os.path.isdir(os.path.join("../platform", c)):
        if "_" not in c and "all" not in c and "MASTER" not in c and "unmaintained" not in c:
            cams.append(c)

cams = sorted(cams)
#~ print len(cams), cams

FD = {}
AF = []
N = {}

for c in cams:
    cmd = "cpp -I../platform/%s -I../src ../src/config-defines.h -dM | grep FEATURE" % c
    F = run(cmd)
    for f in F.split('\n'):
        f = f.replace("#define", "").strip()
        FD[c,f] = True
        AF.append(f)
        N[c] = N.get(c, 0) + 1

AF = list(set(AF))
AF.sort()

with open("features.csv", "w", newline="") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["Feature"] + cams)
    for f in AF:
        row = [f]
        for c in cams:
            row.append("*" if FD.get((c,f)) else "")
        writer.writerow(row)
