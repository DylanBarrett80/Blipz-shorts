E = lambda st, k, sl, vol: dict(st=st, k=k, sl=sl, vol=vol)
SCRIPT = [
  ('In this town, your dog comes home in a crazy outfit every morning.', [E(0.5,1.6,0.5,1.0)]),
  ('Today, my dog came home in a pink tutu!', [E(1.0,1.7,1.0,1.08)]),
  ('So tonight, I followed him out the doggy door.', [E(-0.5,1.4,-0.5,0.92)]),
  ('Every dog in town was sneaking into the old barn.', [E(0.0,1.5,0.0,0.96)]),
  ('Inside, something went zip, zip, zip!', [E(0.0,1.5,1.0,0.98)]),
  ('It was a tiny raccoon, with a sewing machine!', [E(1.5,1.8,0.5,1.1)]),
  ('She dreamed of a fashion show. But nobody ever came.', [E(0.5,1.6,0.0,1.0), E(-1.0,1.5,-2.0,0.88)]),
  ('So the dogs became her models, every night!', [E(0.0,1.5,-0.5,0.98)]),
  ("So I said: let's put on the show, for the whole town!", [E(0.5,1.6,1.0,1.04)]),
  ("So if your dog comes home in a tutu... he's a model now.", [E(0.0,1.5,0.0,0.98), E(1.0,1.7,-0.5,1.04)]),
  ('What outfit would YOU make for your pet?', [E(1.0,1.7,4.5,1.06)]),
]
