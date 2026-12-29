# Build guide

How to build a 60 cm tower on a sliding table and answer one question: **does a swinging weight make the tower sway less?** Shake it with the weight swinging, shake it again with the weight taped still, and compare.

Every size matches the [CAD model](cad). The tower hasn't been built yet, so stiffness, sway and timing are estimates until they're measured.

**Safety:** have a shop tech or professor look over the design first. Cut with a metal ruler and a sharp knife, away from your fingers, and wear safety glasses to saw.

## 1. Parts and pieces

The [materials list](materials.md) has every part to buy and piece to cut.

- Cut all four strips from the same sheet. If one is wider, the tower twists.
- In one end of the string bar, saw a thin slot 21 mm deep, down the middle. It should reach just past the bar's centre.
- Find two scrap wood blocks at least 40 mm tall and no more than 25 mm deep. They limit how far the table moves.

## 2. Build the tower

"Along the shake" means along the 320 mm side of the bottom sheet.

1. **Mark the strips.** Tape all four side by side and draw lines across them at 145, 295, 445 and 595 mm from the bottom. These are the undersides of the floors.
2. **Glue 5 blocks to each strip.** Turn each block so its 15 mm side runs across the strip. Put one flush with the bottom end, and one with its top on each line.
3. **Glue the string bar** under the centre of one floor. Point its long side across the shake, with the slot opening downward. This is the top floor.
4. **Glue the floors on.** Lay two strips on edge, one at each side of the floors, with the blocks facing in. Glue each floor onto its blocks, flush with the strips' outer edges, then add the other two strips. The strips go on two opposite sides only, and their ends finish level with the top floor.
5. **Check it.** The tower should stand straight, bend easily one way and feel stiff the other way.
6. **Weigh it** with the phone, in its case, and the two medium elastics. The CAD model estimates 360 g.

## 3. Build the shake table

1. Glue the foot pads under the corners of the bottom sheet, 5 mm in from the long sides and 6 mm in from the short ends. They keep the sheet from rocking on the elastics.
2. Mark four ball spots on the bottom sheet, 90 mm from the centre in both directions.
3. Glue the tower to the middle of the top sheet, 55 mm in from every edge. The strips' wide faces must point along the shake. Let it cool fully.
4. Set the balls on their marks and lower the top sheet onto them.
5. Loop a large elastic around both sheets on each side, 115 mm from the centre. Run them across the shake. The top should slide and spring back.
6. Clamp the ends of the bottom sheet to a heavy table.
7. Clamp or glue one scrap block at each end of the bottom sheet, 2 mm from the top sheet. Set the gap with a ruler.

## 4. Add the phone and weight

The design fits an iPhone 16 Plus in a case.

1. Lay the phone flat on the top floor with its long side along the shake. It hangs about 7 mm past each end. If it rocks on the camera bump, put folded paper under the low end.
2. Hold it down with the two medium elastics, 45 mm each side of the centre. Try to shake it loose by hand before trusting it.
3. Work out the number of washers: tower plus phone weight × 0.05 ÷ 3.6 g. At 360 g that's 5.
4. Tie the toothpick across the end of the string and thread the washers on above it. A plain knot would slip through the holes.
5. Slide the string into the slot so the **middle of the washers hangs 75 mm below the bar**. Wrap the loose end around the bar and tape it.

## 5. Tune the weight

1. **Tape the washers still**, pulled up against the string bar.
2. **Time the sway.** Hold the table still, push the top about 2 cm along the shake and let go. Time 10 full swings, three times, and average. Then f = 10 ÷ time. The estimate is about 1.8 swings per second, so 10 swings should take about 5.5 seconds.
3. **Set the string:** L = 9.81 ÷ (4π²f²), in metres, from the bar to the middle of the washers. At 1.82 swings per second that's 75 mm. The CAD model shows 70 mm because it leaves the washers out of the timing. In the simulation, anything from 70 to 80 mm works about equally well.
4. **Measure how fast it calms down.** Record a push in the phyphox app with the washers still taped. Note one peak, A, and the peak 10 swings later, B. Damping = ln(A ÷ B) ÷ (20π). Expect roughly 0.02 to 0.04.
5. **Set a metronome** to 60 × f beats per minute, about 109. One beat is one full back-and-forth.
6. **Fine-tune.** Free the washers and do a short shake at the calculated length, then 5 mm shorter and 5 mm longer. Keep whichever sways least.

## 6. Run the tests

**Move the table only 2 mm each way.** That's the gap to the stop blocks. At 1 cm the estimate is 13 to 25 cm of sway, which could permanently bend the strips.

1. Open "Acceleration (without g)" in phyphox and set a timed run, so nobody touches the phone during the test.
2. Slide the table back and forth on the beat for 15 seconds, just reaching the stops. Stop early if the top sways more than 8 cm.
3. Write down the largest y value. On an iPhone, y runs along the long side, which is the shake direction.
4. Let the tower go completely still.
5. Do 5 runs swinging and 5 taped, taking turns. That way, if the glue loosens over time, it affects both sets equally.
6. Film every run from the side, with a ruler behind the top floor.

**Reduction** = (taped − swinging) ÷ taped × 100%, using the averages.

**Sway in metres** = peak ÷ (4π²f²). This includes the 2 mm that the table itself moves.

## 7. Compare with the simulation

Put the measurements into the six numbers at the top of [`compare_test.py`](compare_test.py) and run it.

- `SWAY_MASS` is about 0.8 × the tower plus phone weight. The top moves the most, so the lower floors count for less.
- `SHAKE` is the distance that the table really moved each way. Check it in the video.

With the estimates above, it predicts 4.8 cm taped, 0.7 cm swinging and an 85% reduction. With 0.04 damping, that drops to 73%. A real tower should do worse, since nobody shakes a table perfectly on the beat.

## If something goes wrong

| Problem | Likely cause | Fix |
|---|---|---|
| The weight barely helps | String is the wrong length | Time the sway again and reset the string |
| Tower sways faster than 2.5 times per second | Strips are too stiff | Use thinner or narrower strips |
| Tower sways slower than 1.5 times per second, or leans | Strips are too soft | Use thicker or wider strips |
| Tower twists | Strips or blocks don't match | Check widths and block positions |
| Washers spin or hit the bar | Shaking too hard | Close the gap at the stop blocks |
| Results jump around between runs | Off the beat, or loose glue | Practise with the metronome and check every joint |

Guide written with Claude (AI).
