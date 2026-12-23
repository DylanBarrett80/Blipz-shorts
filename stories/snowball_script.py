E = lambda st, k, sl, vol: dict(st=st, k=k, sl=sl, vol=vol)
SCRIPT = [
  ('In this town, every snowball you throw comes flying back.', [E(0.5,1.6,0.5,1.0)]),
  ('This morning, one hit ME right in the face!', [E(1.5,1.8,1.0,1.1)]),
  ("It got the mayor's hat, the mailman, and the dog!", [E(1.0,1.7,0.5,1.06)]),
  ('Then a giant snowball rolled right up to my door.', [E(0.0,1.5,0.0,0.98)]),
  ('It cracked open, and out popped a tiny snow fox!', [E(1.5,1.8,0.5,1.1)]),
  ('He was throwing them back because nobody played with him.', [E(-1.0,1.5,-1.5,0.9)]),
  ('So the whole town had a giant snowball fight with him!', [E(1.0,1.7,0.5,1.06)]),
  ('So if a snowball hits you, throw one back!', [E(0.5,1.6,0.0,1.02)]),
  ('Who would YOU hit with a snowball?', [E(1.0,1.7,4.5,1.06)]),
]
