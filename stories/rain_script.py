E = lambda st, k, sl, vol: dict(st=st, k=k, sl=sl, vol=vol)
SCRIPT = [
  ('In this town, it rains something crazy on your house every day.', [E(0.5,1.6,0.5,1.0)]),
  ('Today, it rained popcorn right on my head!', [E(1.0,1.7,1.0,1.06)]),
  ('My neighbor got jelly beans. The mayor got spaghetti!', [E(0.5,1.6,0.5,1.02), E(1.0,1.7,0.5,1.06)]),
  ('Then a tiny cloud came down to my window.', [E(-0.5,1.4,-0.5,0.94)]),
  ('And something on it was waving a magic wand!', [E(1.0,1.7,0.5,1.06)]),
  ('It was a baby penguin! And it was her first winter!', [E(1.0,1.7,0.0,1.06), E(0.5,1.6,0.5,1.02)]),
  ('She was supposed to make snow. But she only made snacks!', [E(0.0,1.5,-1.0,0.96), E(1.0,1.7,0.5,1.04)]),
  ('So we held the wand together, and wished!', [E(0.0,1.5,0.0,0.98)]),
  ('Real snow! The whole town got a snow day!', [E(1.5,1.7,0.5,1.1), E(1.0,1.7,0.0,1.06)]),
  ('So if it rains popcorn on you... wave hi!', [E(0.0,1.5,0.0,0.96), E(0.5,1.6,-0.5,1.0)]),
  ('What would YOU want it to rain?', [E(1.0,1.7,4.5,1.06)]),
]
