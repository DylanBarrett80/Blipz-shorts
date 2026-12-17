E = lambda st, k, sl, vol: dict(st=st, k=k, sl=sl, vol=vol)
SCRIPT = [
  ('In this town, the ice cream truck comes every day at noon.', [E(0.5,1.5,0.0,1.0)]),
  ('But nobody has ever seen the driver.', [E(-0.5,1.5,-1.0,0.92)]),
  ('The ice cream is always perfect. Never melted.', [E(0.5,1.5,0.0,1.0), E(0.0,1.5,-1.0,0.96)]),
  ('Today, I chased it.', [E(1.0,1.6,0.5,1.05)]),
  ('It drove straight into the woods.', [E(0.0,1.5,1.0,0.98)]),
  ('The door was cracked open. I peeked inside.', [E(-0.5,1.4,0.0,0.92), E(-0.5,1.5,1.0,0.9)]),
  ('The driver was a tiny dragon.', [E(1.5,1.8,0.5,1.1)]),
  ('Every time he tried to taste his ice cream, it melted.', [E(0.0,1.5,-1.5,0.96)]),
  ("He'd never had a single bite.", [E(-1.0,1.5,-2.0,0.88)]),
  ('So I fed him a scoop, really fast.', [E(1.0,1.6,1.0,1.04)]),
  ('His first bite ever. Happy smoke came out of his ears.', [E(1.0,1.6,0.5,1.04), E(1.5,1.7,0.0,1.08)]),
  ('Now I ride with him every day at noon.', [E(1.0,1.6,0.0,1.02)]),
  ('What flavor would you give him?', [E(1.0,1.7,4.5,1.06)]),
]
