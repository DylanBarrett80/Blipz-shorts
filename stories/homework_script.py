E = lambda st, k, sl, vol: dict(st=st, k=k, sl=sl, vol=vol)
SCRIPT = [
  ('In this town, your homework finishes itself overnight.', [E(0.5,1.6,0.5,1.0)]),
  ('But today, mine came back covered in purple fur!', [E(1.0,1.7,1.0,1.06)]),
  ('So I hid in the class closet.', [E(-0.5,1.4,-0.5,0.92)]),
  ('When it got dark, the desks started to shake.', [E(0.5,1.6,1.0,1.0)]),
  ('Something huge crawled out of the floor!', [E(1.0,1.7,0.5,1.06)]),
  ('A fuzzy purple monster, doing everyone\'s homework!', [E(1.5,1.8,0.0,1.1)]),
  ('He wanted to go to school. But he was way too big.', [E(0.0,1.5,0.0,0.98), E(-1.0,1.5,-2.0,0.88)]),
  ('So I brought him to class for show and tell.', [E(0.5,1.6,0.5,1.02)]),
  ('Everybody screamed. Then everybody hugged him.', [E(1.5,1.7,-0.5,1.08), E(1.0,1.6,-0.5,1.02)]),
  ('Now my homework never finishes itself.', [E(0.5,1.6,-0.5,1.0)]),
  ("What's YOUR favorite subject?", [E(1.0,1.7,4.5,1.06)]),
]
