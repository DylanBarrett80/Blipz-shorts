E = lambda st, k, sl, vol: dict(st=st, k=k, sl=sl, vol=vol)
SCRIPT = [
  ('In this town, your Christmas cookies run away.', [E(0.5,1.6,0.5,1.0)]),
  ('This morning, one jumped right out of MY hand!', [E(1.5,1.8,1.0,1.1)]),
  ("Grandma's, the mayor's, and even Santa's plate!", [E(1.0,1.7,0.5,1.06)]),
  ('Then all the cookies came marching back to my door.', [E(0.0,1.5,0.0,0.98)]),
  ('Riding on their sled was a tiny mouse in a Santa hat!', [E(1.5,1.8,0.5,1.1)]),
  ('He had nobody to share Christmas cookies with.', [E(-1.0,1.5,-1.5,0.9)]),
  ('So the whole town threw a giant cookie party for him!', [E(1.0,1.7,0.5,1.06)]),
  ('So if your cookie runs away... save a crumb for him!', [E(0.0,1.5,0.0,0.98), E(0.5,1.6,0.0,1.02)]),
  ("What's YOUR favorite Christmas cookie?", [E(1.0,1.7,4.5,1.06)]),
]
