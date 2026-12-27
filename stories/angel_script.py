E = lambda st, k, sl, vol: dict(st=st, k=k, sl=sl, vol=vol)
SCRIPT = [
  ('In this town, your snow angel flies away.', [E(0.5,1.6,0.5,1.0)]),
  ('This morning, mine jumped up and flew off!', [E(1.5,1.8,1.0,1.1)]),
  ("The mayor's, Grandma's, and even my dog's!", [E(1.0,1.7,0.5,1.06)]),
  ('They all flew to the park, around something glowing.', [E(0.0,1.5,0.0,0.98)]),
  ('It was a tiny baby star!', [E(1.5,1.8,0.5,1.1)]),
  ('She fell from the sky and could not get home.', [E(-1.0,1.5,-1.5,0.9)]),
  ('So the whole town made snow angels to lift her up!', [E(1.0,1.7,0.5,1.06)]),
  ('So if your snow angel flies away... look up and wave!', [E(0.0,1.5,0.0,0.98), E(0.5,1.6,0.0,1.02)]),
  ('What would YOU wish for on a star?', [E(1.0,1.7,4.5,1.06)]),
]
