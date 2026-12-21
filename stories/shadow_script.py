E = lambda st, k, sl, vol: dict(st=st, k=k, sl=sl, vol=vol)
SCRIPT = [
  ('In this town, your shadow turns into an animal at sunset.', [E(0.5,1.6,0.5,1.0)]),
  ("My mom's is a giraffe. My dad's is a T-rex!", [E(0.5,1.6,0.5,1.02), E(1.5,1.8,1.0,1.1)]),
  ('And mine? A tiny duck. Every single day!', [E(0.0,1.5,0.5,0.98), E(-0.5,1.5,0.0,0.96), E(1.0,1.7,0.5,1.06)]),
  ('Today, my duck shadow waddled away, so I followed it.', [E(0.5,1.6,0.5,1.02)]),
  ('Behind a tree, I found a tiny glowing firefly.', [E(0.0,1.5,-0.5,0.96)]),
  ('She was making the shadow animals with her light!', [E(1.5,1.8,0.5,1.1)]),
  ('She did it because nobody ever played with her.', [E(-1.0,1.5,-1.5,0.9)]),
  ('So the whole town made shadow animals with her!', [E(1.0,1.7,0.5,1.06)]),
  ('And now my shadow is a dragon. Finally!', [E(0.5,1.6,0.5,1.02), E(1.5,1.8,1.0,1.1)]),
  ('What animal would YOUR shadow be?', [E(1.0,1.7,4.5,1.06)]),
]
