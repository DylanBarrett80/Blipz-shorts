E = lambda st, k, sl, vol: dict(st=st, k=k, sl=sl, vol=vol)
SCRIPT = [
  ('In this town, something bites your pancakes every night.', [E(0.5,1.6,0.5,1.0)]),
  ('This morning, it bit my birthday stack!', [E(1.0,1.7,1.0,1.06)]),
  ('So I hid under the table with a flashlight.', [E(-0.5,1.4,-0.5,0.92)]),
  ('At midnight, the window glowed silver.', [E(0.0,1.5,0.5,0.96)]),
  ('Something floated in, and opened its mouth!', [E(1.0,1.7,0.5,1.06)]),
  ('It was the moon! A tiny, hungry moon!', [E(1.5,1.8,0.5,1.1), E(1.0,1.7,0.0,1.06)]),
  ("She'd gotten too thin. Pancakes make her round again.", [E(-1.0,1.5,-2.0,0.88), E(0.0,1.5,0.0,0.96)]),
  ('So I cooked her the biggest stack ever.', [E(0.5,1.6,0.5,1.02)]),
  ('She ate every bite and glowed perfectly round!', [E(1.5,1.7,-0.5,1.08)]),
  ('So when the moon is full, check your pancakes for one tiny bite.', [E(0.5,1.6,-0.5,1.0)]),
  ("What's YOUR favorite pancake topping?", [E(1.0,1.7,4.5,1.06)]),
]
