E = lambda st, k, sl, vol: dict(st=st, k=k, sl=sl, vol=vol)
SCRIPT = [
  ('In this town, your sled slides UP the hill.', [E(0.5,1.6,0.5,1.0)]),
  ('This morning, mine zoomed up with ME on it!', [E(1.5,1.8,1.0,1.1)]),
  ("The mayor's, the mailman's, and even Grandma's!", [E(1.0,1.7,0.5,1.06)]),
  ('At the top, something was pulling every rope.', [E(0.0,1.5,0.0,0.98)]),
  ('Out popped a tiny polar bear cub!', [E(1.5,1.8,0.5,1.1)]),
  ('He just wanted somebody to slide down with.', [E(-1.0,1.5,-1.5,0.9)]),
  ('So the whole town slid down the hill with him!', [E(1.0,1.7,0.5,1.06)]),
  ('So if your sled slides uphill... hold on tight!', [E(0.0,1.5,0.0,0.98), E(0.5,1.6,0.0,1.02)]),
  ("What's YOUR favorite snow day thing?", [E(1.0,1.7,4.5,1.06)]),
]
