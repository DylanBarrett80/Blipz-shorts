E = lambda st, k, sl, vol: dict(st=st, k=k, sl=sl, vol=vol)
SCRIPT = [
  ('In this town, the bath bubbles float you away.', [E(0.5,1.6,0.5,1.0)]),
  ('Last night, one floated ME right out of the tub!', [E(1.5,1.8,1.0,1.1)]),
  ('Then the Mayor. Then Grandma. Then the dog!', [E(0.5,1.6,0.5,1.02), E(0.8,1.6,0.5,1.04), E(1.5,1.8,1.0,1.1)]),
  ('Every bubble floated to the old water tower.', [E(0.0,1.5,0.0,0.98)]),
  ('Then the whole tower shook, and went HIC!', [E(1.0,1.7,0.5,1.06)]),
  ('Inside was a tiny baby hippo, with the hiccups!', [E(1.5,1.8,0.5,1.1)]),
  ('Every hiccup made a bubble, and every bubble grabbed someone!', [E(1.0,1.7,0.5,1.06)]),
  ('So the whole town yelled BOO, and her hiccups popped away!', [E(1.5,1.8,0.5,1.1)]),
  ('Now she only hiccups on bath night.', [E(0.5,1.6,-0.5,1.0)]),
  ('How do YOU get rid of hiccups?', [E(1.0,1.7,4.5,1.06)]),
]
