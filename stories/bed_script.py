E = lambda st, k, sl, vol: dict(st=st, k=k, sl=sl, vol=vol)
SCRIPT = [
  ('In this town, your bed rolls away while you sleep.', [E(0.5,1.6,0.5,1.0)]),
  ('This morning, I woke up in the middle of the street!', [E(1.5,1.8,1.0,1.1)]),
  ("Grandma woke up on a roof, the mayor on the pond, and the dog in a tree!", [E(1.0,1.7,0.5,1.06)]),
  ('Every bed had tiny paw prints all around it.', [E(0.0,1.5,0.0,0.98)]),
  ('Then something under MY bed started to snore!', [E(0.5,1.6,0.5,1.02)]),
  ('It was a tiny, sleepy baby sloth!', [E(1.5,1.8,0.5,1.1)]),
  ('He just wanted someone to read him a bedtime story.', [E(-1.0,1.5,-1.5,0.9)]),
  ('So now the whole town reads him one, and the beds stay home!', [E(1.0,1.7,0.5,1.06)]),
  ("What's YOUR favorite bedtime story?", [E(1.0,1.7,4.5,1.06)]),
]
