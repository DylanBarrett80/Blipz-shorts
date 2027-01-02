E = lambda st, k, sl, vol: dict(st=st, k=k, sl=sl, vol=vol)
SCRIPT = [
  ('In this town, shopping carts zoom away with you inside.', [E(0.5,1.6,0.5,1.0)]),
  ('At the store, mine zoomed off with ME in it!', [E(1.5,1.8,1.0,1.1)]),
  ('Then the Mayor. Then Grandma. Then the dog!', [E(0.5,1.6,0.5,1.02), E(0.8,1.6,0.5,1.04), E(1.5,1.8,1.0,1.1)]),
  ('Every cart came back full of grass!', [E(0.0,1.5,0.0,0.98)]),
  ('Then the carts at the store went BOING! BOING!', [E(1.0,1.7,0.5,1.06), E(1.5,1.8,1.0,1.1)]),
  ('Out popped a tiny baby kangaroo!', [E(1.5,1.8,0.5,1.1)]),
  ('He pushed our carts because he wanted somebody to race!', [E(1.0,1.7,0.5,1.06)]),
  ('So now the whole town races him, and he ALWAYS wins!', [E(1.5,1.8,0.5,1.1)]),
  ("What's YOUR favorite thing to ride?", [E(1.0,1.7,4.5,1.06)]),
]
