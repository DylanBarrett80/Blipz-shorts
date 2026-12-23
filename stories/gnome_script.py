E = lambda st, k, sl, vol: dict(st=st, k=k, sl=sl, vol=vol)
SCRIPT = [
  ('In this town, the garden gnomes move every night.', [E(0.5,1.6,0.5,1.0)]),
  ('This morning, every gnome in town was in MY yard!', [E(1.0,1.7,1.0,1.06)]),
  ('One on the roof. One in the mailbox. One in my cereal!', [E(0.5,1.6,0.5,1.02), E(0.8,1.6,0.5,1.04), E(1.5,1.8,1.0,1.1)]),
  ('That night, something tapped on my window.', [E(-0.5,1.4,-0.5,0.94)]),
  ('It was a tiny baby gnome, and she was shivering!', [E(1.0,1.7,0.0,1.06)]),
  ("The gnomes' lights were broken, so they came to see mine.", [E(-0.5,1.5,-1.0,0.94)]),
  ('So the whole town gave them a tiny light show!', [E(1.0,1.7,0.5,1.06)]),
  ('Now every gnome in town glows at night.', [E(0.5,1.6,0.0,1.02)]),
  ('So if a gnome is in your yard, he likes your lights!', [E(0.5,1.6,0.0,1.02)]),
  ('What would YOU name a gnome?', [E(1.0,1.7,4.5,1.06)]),
]
