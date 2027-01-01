E = lambda st, k, sl, vol: dict(st=st, k=k, sl=sl, vol=vol)
SCRIPT = [
  ('In this town, your fridge throws food at you.', [E(0.5,1.6,0.5,1.0)]),
  ('Last night, mine threw a whole pizza at ME!', [E(1.5,1.8,1.0,1.1)]),
  ('Then the Mayor. Then Grandma. Then the dog!', [E(0.5,1.6,0.5,1.02), E(0.8,1.6,0.5,1.04), E(1.5,1.8,1.0,1.1)]),
  ('Every fridge was full of snow, and tiny flipper prints.', [E(0.0,1.5,0.0,0.98)]),
  ('Then the big freezer at the store shook, and went ARF!', [E(1.0,1.7,0.5,1.06)]),
  ('Inside was a tiny baby walrus!', [E(1.5,1.8,0.5,1.1)]),
  ('He was too hot, so he pushed the food out to fit!', [E(1.0,1.7,0.5,1.06)]),
  ('So the town built him an igloo, but he still throws the pizza!', [E(1.5,1.8,0.5,1.1)]),
  ("What's YOUR favorite snack?", [E(1.0,1.7,4.5,1.06)]),
]
