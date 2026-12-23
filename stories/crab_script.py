E = lambda st, k, sl, vol: dict(st=st, k=k, sl=sl, vol=vol)
SCRIPT = [
  ('In this town, your house moves somewhere crazy every night.', [E(0.5,1.6,0.5,1.0)]),
  ('This morning, my house was on top of the bakery!', [E(1.0,1.7,1.0,1.06)]),
  ('My neighbor\'s was in the pond. The mayor\'s was up a tree!', [E(0.5,1.6,0.5,1.02), E(1.0,1.7,0.5,1.06)]),
  ('Then tonight, my whole house started to shake.', [E(-0.5,1.4,-0.5,0.94)]),
  ('Something tiny was lifting it up... with claws!', [E(0.0,1.5,0.0,0.98), E(1.0,1.7,0.5,1.06)]),
  ('It was a baby hermit crab! And he had no shell!', [E(1.0,1.7,0.0,1.06), E(0.5,1.6,0.5,1.02)]),
  ('He was trying on every house, to find one that fit.', [E(0.0,1.5,-1.0,0.96)]),
  ('So I gave him my old dollhouse. A perfect fit!', [E(0.0,1.5,0.0,0.98), E(1.0,1.7,0.5,1.06)]),
  ('Everybody got their house back, and we threw him a party!', [E(1.5,1.7,0.5,1.1)]),
  ('So if your house is up a tree... he\'s just trying it on!', [E(0.0,1.5,0.0,0.96), E(0.5,1.6,-0.5,1.0)]),
  ('What would YOUR dream house be?', [E(1.0,1.7,4.5,1.06)]),
]
