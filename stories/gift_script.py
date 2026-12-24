E = lambda st, k, sl, vol: dict(st=st, k=k, sl=sl, vol=vol)
SCRIPT = [
  ('In this town, your Christmas presents hop around by themselves.', [E(0.5,1.6,0.5,1.0)]),
  ('This morning, mine hopped right onto my head!', [E(1.0,1.7,1.0,1.06)]),
  ('One hopped on the roof. One on a snowman. One on Grandma!', [E(0.5,1.6,0.5,1.02), E(0.8,1.6,0.5,1.04), E(1.5,1.8,1.0,1.1)]),
  ('At midnight, my present started to giggle.', [E(-0.5,1.4,-0.5,0.94)]),
  ('The bow popped off, and out jumped a tiny elf!', [E(1.5,1.8,0.5,1.1)]),
  ('Elves wrap presents all year, but never get to see one opened!', [E(-0.5,1.5,-1.0,0.94)]),
  ('So on Christmas morning, the whole town opened presents together!', [E(1.0,1.7,0.5,1.06)]),
  ('And the elves cheered the loudest!', [E(1.5,1.7,0.0,1.08)]),
  ('So if your present hops... open it gently!', [E(0.0,1.5,0.0,0.96), E(0.5,1.6,-0.5,1.0)]),
  ("What's YOUR dream present?", [E(1.0,1.7,4.5,1.06)]),
]
