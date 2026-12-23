#!/usr/bin/env python3
"""PRISMA 7.71.1 (Prisma Desk chat), a small correction for 7.71.0. usage: python3 prisma-desk-7711.py PROGRAM_DIR NEW_VERSION
1. src/light.js: by night the pixel strips of the stage threw far too much light. StageLight.strips() adds up 7104 pixels whose colours go up to 71 while they
   flash, so in the look PRISMA starts with the sum swung between 30,000 and 112,000 (the wash alone gives about 300) and the key light stood at its maximum:
   crowd, field and food stalls were blown out in one colour in every night view. Now the strips count 0.02 instead of 0.7, and the sum of all stage light
   is limited softly: up to 800 it counts in full, above that less and less, never more than 2400. With the strips off nothing changes.
2. src/fair.js: the old cushions and planters of the chill-out corner are taken out again (since 7.70.1 their shape has another name, so they stayed
   inside the new ones and showed at the edges).
Every edit has to be found exactly once, otherwise nothing is written."""
import sys, os, re, hashlib
D, VER = sys.argv[1], sys.argv[2]
P = lambda n: os.path.join(D, n)
EDITS = {
 'src/light.js': [
  ('strip: 0.7,', 'strip: 0.02,'),
  ('    let n = 0; for (const o of Q) {',
   '    { const S = Math.max(sr, sg, sb); if (S > 800) { const m = (800 + 1600 * (1 - Math.exp((800 - S) / 1600))) / S; sr *= m; sg *= m; sb *= m; for (const o of Q) { o[0] *= m; o[1] *= m; o[2] *= m; } } } /* 7.71.1: up to 800 the light of the stage counts in full, above that less and less, never more than 2400: as a camera would be set */\n    let n = 0; for (const o of Q) {'),
 ],
 'src/fair.js': [
  ('if ((m.isInstancedMesh && b === "BoxGeometry") || (b === "BoxGeometry" && (h === 5013368 || h === 2373832)) || (b === "ConeGeometry" && h === 4164150)) gone.push(m);',
   'if ((m.isInstancedMesh && b === "BoxGeometry") || h === 5013368 || h === 2373832 || h === 4164150) gone.push(m);'),
 ],
}
out = {}
for f, L in EDITS.items():
    s = open(P(f), encoding='utf-8').read()
    for a, b in L:
        assert s.count(a) == 1, (f, s.count(a), a[:70])
        s = s.replace(a, b)
    out[f] = s
q = open(P('package.json'), encoding='utf-8').read()
out['package.json'] = re.sub(r'("version":\s*")[^"]+(")', r'\g<1>' + VER + r'\2', q, count=1)
for f, s in out.items():
    open(P(f), 'w', encoding='utf-8').write(s)
    print(hashlib.sha256(s.encode()).hexdigest()[:8], f)
