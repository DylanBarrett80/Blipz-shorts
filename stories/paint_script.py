E = lambda st, k, sl, vol: dict(st=st, k=k, sl=sl, vol=vol)
SCRIPT = [
  ('In this town, your house turns a crazy new color every morning.', [E(0.5,1.6,0.5,1.0)]),
  ('Today, mine was covered in pink polka dots!', [E(1.0,1.7,1.0,1.08)]),
  ('And my neighbors got zebra stripes and rainbows!', [E(1.0,1.7,0.5,1.04)]),
  ('So tonight, I hid in the bushes with a flashlight.', [E(-0.5,1.4,-0.5,0.92)]),
  ('At midnight, I heard splish, splash, splish!', [E(0.0,1.5,1.0,0.98)]),
  ('It was a tiny chameleon, with a giant paintbrush!', [E(1.5,1.8,0.5,1.1)]),
  ("But he was stuck being gray. He couldn't change color!", [E(-0.5,1.5,-1.0,0.92), E(-1.0,1.5,-2.0,0.88)]),
  ('So he painted our houses, just to see some color.', [E(0.0,1.5,-0.5,0.96)]),
  ('So I dipped my brush and said: hold still!', [E(0.5,1.6,1.0,1.04)]),
  ("Now he's every color of the rainbow. And so is our town!", [E(1.0,1.7,0.0,1.06), E(1.5,1.7,-0.5,1.08)]),
  ('What color would YOU paint your house?', [E(1.0,1.7,4.5,1.06)]),
]
