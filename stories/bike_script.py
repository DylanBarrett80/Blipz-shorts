E = lambda st, k, sl, vol: dict(st=st, k=k, sl=sl, vol=vol)
SCRIPT = [
  ('In this town, your bike rides away by itself at night.', [E(0.5,1.6,0.5,1.0)]),
  ('This morning, mine was stuck on top of the slide!', [E(1.0,1.7,1.0,1.06)]),
  ('So tonight, I hid in the leaves and waited.', [E(-0.5,1.4,-0.5,0.92)]),
  ('At midnight, my bike started to wobble.', [E(0.5,1.6,1.0,1.0)]),
  ('Somebody tiny was riding it.', [E(0.0,1.5,0.5,0.96)]),
  ('A little ghost! And she kept falling off.', [E(1.5,1.8,0.5,1.1), E(0.0,1.5,-1.0,0.98)]),
  ("She'd never learned to ride a bike.", [E(-1.0,1.5,-2.0,0.88)]),
  ('So I held the seat and ran beside her.', [E(0.5,1.5,0.5,1.0)]),
  ('Then I let go. She did it all by herself!', [E(0.0,1.5,0.0,0.98), E(1.5,1.7,0.5,1.08)]),
  ('Now my bike rides away every night. I let her borrow it.', [E(1.0,1.6,0.0,1.02), E(0.5,1.5,-0.5,1.0)]),
  ('What would YOU teach a ghost?', [E(1.0,1.7,4.5,1.06)]),
]
