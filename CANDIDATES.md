# One image prompt — candidates

Gate: the whole entry.txt is 1-140 characters, exactly two lines. Line 1 is a
reusable prompt for many subjects, line 2 names the one concrete detail it
forces. No generic quality words (beautiful, stunning, realistic, 8k...).
So the forced detail must sit inside line 1 itself, and line 2 just names it.

1. "[subject] at work in low window light, sleeves rolled, a chipped enamel
   mug steaming beside it" / "a chipped enamel mug"
   Human-flavoured; "sleeves rolled" fails for animals, objects, places.
2. "[subject] in raking side light, worn materials, dust in the air, one
   scuffed brass hinge catching the light" / "a scuffed brass hinge"
   Hinge only fits doors, boxes, gates — not many subjects.
3. "[subject] caught mid-motion, low sun through a window, its long shadow
   across cracked plaster" / "its long shadow on cracked plaster"
   Shadow works almost anywhere; plaster narrows it to interiors.
4. "[subject], eye-level, late-afternoon light from the left, worn wood and
   wool, steam curling off a mug" / "steam curling off a mug"
   Warm and concrete; the mug anchors it to kitchens and desks.
5. "[subject] close up, one hand's breadth of worn texture, breath fogging
   cold air, frost on the nearest edge" / "frost on the nearest edge"
   Seasonal; fails for summer or indoor subjects.
6. "[subject] in a lived-in room, morning light, creased linen, a cat asleep
   in the one warm patch of sun" / "a cat asleep in the sun patch"
   Charming, but the cat steals every subject it is pointed at.
7. "[subject] mid-task, window light from the left, scuffed surfaces, one
   chipped enamel mug steaming at its elbow" / "a chipped enamel mug"
   "At its elbow" again assumes a person.
8. "[subject] seen from slightly above, soft window light, worn wood, dust
   motes, a chipped enamel mug steaming nearby" / "a chipped enamel mug"
   No body parts assumed; the mug can sit beside a person, a dog, a still
   life, a shop counter. Angle, light source, materials and air are all
   concrete nouns a model can obey for almost any subject.

Pick: candidate 8, tightened. It is paste-ready with a [subject] slot, every
clause is a concrete visual instruction (angle, light, material, air), it
forces exactly one named detail, and it spends no characters on quality
words. Final wording gets trimmed so both lines plus the newline stay well
under the 140-character gate.
