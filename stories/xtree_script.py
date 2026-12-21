E = lambda st, k, sl, vol: dict(st=st, k=k, sl=sl, vol=vol)
SCRIPT = [
  ('In this town, your Christmas tree decorates itself every night.', [E(0.5,1.6,0.5,1.0)]),
  ("Mine got rubber ducks! My neighbor's got pizza!", [E(1.0,1.7,1.0,1.06), E(1.5,1.7,0.5,1.08)]),
  ('The next night, tacos. Then spaghetti. Then socks!', [E(0.5,1.6,0.5,1.02), E(0.8,1.6,0.5,1.04), E(1.5,1.8,1.0,1.1)]),
  ('At midnight, my tree started to wiggle.', [E(0.0,1.5,0.0,0.98)]),
  ('Out popped a tiny reindeer with a bag of stuff!', [E(1.5,1.8,0.5,1.1)]),
  ("He couldn't fly yet, so Santa left him behind.", [E(-1.0,1.5,-1.5,0.9)]),
  ('He decorated every tree so Santa would notice him.', [E(0.0,1.5,-0.5,0.96)]),
  ('So the whole town decorated one giant tree for him!', [E(1.0,1.7,0.5,1.06)]),
  ('Santa saw it from the sky, and took him home!', [E(1.5,1.7,0.0,1.08)]),
  ('What would YOU put on your tree?', [E(1.0,1.7,4.5,1.06)]),
]
