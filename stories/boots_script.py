E = lambda st, k, sl, vol: dict(st=st, k=k, sl=sl, vol=vol)
SCRIPT = [
  ('In this town, your boots walk away by themselves.', [E(0.5,1.6,0.5,1.0)]),
  ('This morning, mine walked off with ME still in them!', [E(1.5,1.8,1.0,1.1)]),
  ("The mayor's, Grandma's, and even the mailman's!", [E(1.0,1.7,0.5,1.06)]),
  ('They all marched to the frozen pond.', [E(0.0,1.5,0.0,0.98)]),
  ('And out popped a tiny baby octopus!', [E(1.5,1.8,0.5,1.1)]),
  ('He had eight cold feet, and no boots at all.', [E(-1.0,1.5,-1.5,0.9)]),
  ('So the whole town gave him eight tiny boots!', [E(1.0,1.7,0.5,1.06)]),
  ('So if your boots walk away... follow them to the pond!', [E(0.0,1.5,0.0,0.98), E(0.5,1.6,0.0,1.02)]),
  ('What color would YOUR boots be?', [E(1.0,1.7,4.5,1.06)]),
]
