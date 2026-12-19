E = lambda st, k, sl, vol: dict(st=st, k=k, sl=sl, vol=vol)
SCRIPT = [
  ('In this town, the wind steals every hat at noon.', [E(0.5,1.6,0.5,1.0)]),
  ('Today, it stole my brand new hat from Grandma!', [E(1.0,1.7,1.0,1.06)]),
  ('So I chased it all the way up the hill.', [E(0.5,1.6,0.5,1.02)]),
  ('At the top was a giant pile of hats.', [E(0.0,1.5,0.5,0.98)]),
  ('And on top sat something tiny, and shivering.', [E(-0.5,1.5,-0.5,0.94)]),
  ('It was a baby wind! And her head was freezing!', [E(1.5,1.8,0.5,1.1), E(1.0,1.7,0.0,1.06)]),
  ('She had no hat of her own, so she tried on ours.', [E(-1.0,1.5,-1.5,0.9)]),
  ('So Grandma and I knitted her one, just her size.', [E(0.5,1.6,0.0,1.0)]),
  ("She loved it, and gave back everyone's hats!", [E(1.5,1.7,-0.5,1.08)]),
  ('But sometimes, she still borrows one. Just to try it on.', [E(0.0,1.5,0.0,0.98), E(0.5,1.6,-0.5,1.0)]),
  ('What color hat would YOU knit her?', [E(1.0,1.7,4.5,1.06)]),
]
