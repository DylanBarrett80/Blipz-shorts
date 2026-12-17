E = lambda st, k, sl, vol: dict(st=st, k=k, sl=sl, vol=vol)
SCRIPT = [
  ('In this town, every winter night, the snowmen move closer to your house.', [E(0.0,1.5,0.5,0.98)]),
  ('Nobody ever sees them move.', [E(-0.5,1.4,-1.0,0.9)]),
  ('Last night, one was right outside my window.', [E(0.5,1.6,1.0,1.0)]),
  ('So tonight, I stayed awake.', [E(-0.5,1.4,-0.5,0.92)]),
  ('At midnight, I heard giant footsteps.', [E(0.5,1.6,1.5,1.0)]),
  ('Something huge was carrying the snowmen.', [E(1.0,1.7,0.5,1.06)]),
  ('I followed the footprints to the edge of town.', [E(-0.5,1.4,0.5,0.92)]),
  ('It was a yeti. And he was building a wall.', [E(1.5,1.7,0.0,1.1), E(0.0,1.5,1.0,0.98)]),
  ('Then the blizzard hit.', [E(1.5,1.7,-1.5,1.12)]),
  ('The snowmen blocked the wind. The whole town stayed warm.', [E(0.5,1.5,0.0,1.0), E(1.0,1.6,-0.5,1.02)]),
  ("He'd been protecting us every single winter.", [E(0.0,1.5,-1.5,0.95)]),
  ('So I built him a snowman of his own.', [E(1.0,1.6,0.5,1.02)]),
  ('Should we invite him inside?', [E(1.0,1.7,4.5,1.06)]),
]
