E = lambda st, k, sl, vol: dict(st=st, k=k, sl=sl, vol=vol)
SCRIPT = [
  ('In this town, the lighthouse goes dark for one minute every night.', [E(0.0,1.5,-0.5,0.98)]),
  ("The keeper says it's broken. It's not.", [E(0.0,1.4,0.0,0.95), E(1.0,1.6,-1.5,1.05)]),
  ('Tonight, I hid at the top of the stairs.', [E(-0.5,1.4,0.0,0.9)]),
  ('At eleven fifty nine, he flipped the switch.', [E(0.0,1.5,1.0,0.98)]),
  ('The whole sea went black.', [E(-1.0,1.5,-2.0,0.9)]),
  ('Then the water started to glow.', [E(0.5,1.6,2.0,1.0)]),
  ('Something giant was rising from the waves.', [E(1.0,1.7,1.0,1.06)]),
  ('A whale made of light. And her baby was lost.', [E(1.5,1.7,0.0,1.08), E(-1.0,1.5,-2.0,0.9)]),
  ("Our lighthouse was too bright. The baby couldn't see her glow.", [E(0.0,1.5,-0.5,0.96), E(-0.5,1.5,-1.5,0.92)]),
  ('So every night, the keeper turns it off. Just for them.', [E(0.0,1.5,0.0,0.96), E(-0.5,1.5,-1.0,0.92)]),
  ('Now I help him flip the switch.', [E(1.0,1.6,0.5,1.02)]),
  ('Would you keep this secret?', [E(1.0,1.7,4.5,1.06)]),
]
