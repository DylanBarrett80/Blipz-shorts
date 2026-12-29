E = lambda st, k, sl, vol: dict(st=st, k=k, sl=sl, vol=vol)
SCRIPT = [
  ('In this town, your toothpaste squirts all by itself.', [E(0.5,1.6,0.5,1.0)]),
  ('This morning, mine squirted right in MY face!', [E(1.5,1.8,1.0,1.1)]),
  ('It got the mayor, Grandma, and even the dog!', [E(1.0,1.7,0.5,1.06)]),
  ('Next to every splat... tiny dinosaur footprints.', [E(0.0,1.5,0.0,0.95), E(-0.5,1.5,-0.5,0.95)]),
  ('Then, behind the snowman, something went ROAR!', [E(0.5,1.6,0.5,1.04)]),
  ('It was a tiny baby T-rex!', [E(1.5,1.8,0.5,1.1)]),
  ('His arms were too short to squeeze his toothpaste!', [E(-0.5,1.6,-1.0,0.95)]),
  ('So now the whole town helps him brush, and the toothpaste stays put!', [E(1.0,1.7,0.5,1.06)]),
  ("What's YOUR favorite dinosaur?", [E(1.0,1.7,4.5,1.06)]),
]
