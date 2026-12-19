E = lambda st, k, sl, vol: dict(st=st, k=k, sl=sl, vol=vol)
SCRIPT = [
  ('In this town, the statue in the square moves every night.', [E(0.5,1.6,0.5,1.0)]),
  ('This morning, it was pointing right at my house!', [E(1.0,1.7,1.0,1.06)]),
  ('So that night, I hid in the square to watch.', [E(-0.5,1.4,-0.5,0.92)]),
  ('At midnight, the stone started to crack.', [E(0.0,1.5,-0.5,0.96)]),
  ('Then it stepped down, right in front of me!', [E(1.0,1.7,0.5,1.06)]),
  ("But it wasn't scary. It was a lonely stone kid!", [E(0.0,1.5,-1.0,0.96), E(1.0,1.7,0.0,1.04)]),
  ('He was pointing at my ball. He just wanted to play!', [E(0.0,1.5,0.0,0.98), E(1.0,1.7,0.5,1.04)]),
  ('So I kicked it to him. He kicked it right back!', [E(0.5,1.6,0.5,1.02), E(1.0,1.7,0.5,1.06)]),
  ('Now the whole town plays with him every night.', [E(1.0,1.7,0.0,1.06)]),
  ('So if your statue moved... it just wants to play.', [E(0.0,1.5,0.0,0.96), E(0.5,1.6,-0.5,1.0)]),
  ('What game would YOU play with him?', [E(1.0,1.7,4.5,1.06)]),
]
