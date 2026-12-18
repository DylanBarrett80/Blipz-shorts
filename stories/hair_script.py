E = lambda st, k, sl, vol: dict(st=st, k=k, sl=sl, vol=vol)
SCRIPT = [
  ('In this town, you wake up with a crazy new hairstyle every morning.', [E(0.5,1.6,0.5,1.0)]),
  ('And today was picture day!', [E(1.5,1.8,0.5,1.1)]),
  ('So tonight, I pretended to sleep.', [E(-0.5,1.4,-0.5,0.92)]),
  ('At midnight, I heard snip, snip, snip.', [E(0.0,1.5,1.0,0.96)]),
  ('Something spiky climbed onto my pillow.', [E(0.5,1.6,0.5,1.02)]),
  ('It was a tiny porcupine, holding a comb!', [E(1.5,1.8,0.5,1.1)]),
  ('She wanted to be a hairdresser. But she only had spikes.', [E(0.0,1.5,0.0,0.98), E(-1.0,1.5,-2.0,0.88)]),
  ('So she practiced on all of us while we slept.', [E(0.0,1.5,-0.5,0.96)]),
  ('So I sat up and said: make it amazing.', [E(0.5,1.6,1.0,1.02)]),
  ('Now the whole town wakes up with crazy hair. On purpose.', [E(1.0,1.6,0.0,1.02), E(1.5,1.7,-0.5,1.06)]),
  ('What hairstyle would YOU ask her for?', [E(1.0,1.7,4.5,1.06)]),
]
