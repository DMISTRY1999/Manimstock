# Bridge Pier Thesis Chapter 3 Identification and Quantification of Structural Damage: narration script


## C3S00_Opening  (starts at 00:00:00)

Chapter three! And this is the big one. This is where the thesis stops reviewing other people's work and builds its own tool. Identification and quantification of structural damage.

Let me start with a number. Twenty two point four seven.

Right now that's just a number. But by the end of this video, you'll read it the way a doctor reads an X ray. You'll look at it and say: ah, this pier cracked, its bars yielded, its cover concrete spalled off, and then its bars buckled. And it's almost halfway towards the next damage state. All of that, from one number! Sounds like magic? It's not. It's arithmetic, done very cleverly.

The chapter opens with Mete Sozen again. Damage assessment is not about pointing fingers. It's about learning, evolving, and protecting lives.

Why start there? Because our whole design philosophy, remember, is damage permitted, but no collapse. We let piers get damaged on purpose! So we had better understand exactly how damage starts, and how it grows. That understanding shows us the weak spots, and tells us how to fix them.

Quick memory check. Chapter two ended with a problem in three parts. One: design codes describe damage in states, like spalling or buckling, but the classical damage indices give you a number from zero to one that can't tell you which states happened. Two: the modern strain-based methods quietly assume an order of damage, and vertical shaking can change that order. Three: an inspector after an earthquake can see spalling and buckled bars, but can't read strains inside the pier.

So the goal of this chapter is wonderfully simple to say. One damage index that a designer, an analyst, and an inspector can all read, and agree on.

So here's what you'll be able to do by the end of this lecture. Six things, and by the last one, that mysterious twenty two point four seven will read like a sentence.

Here's the core idea, and I love it. Look at the top of a pier from above. It can move in x, and in y. Now imagine drawing fences around it. The first fence marks how far the top must move before the concrete cracks. The next one, before the bars yield. Then spalling, then buckling, then crushing. The thesis calls this set of fences the damage envelope.

Then you shake the pier with an earthquake, and trace where its top goes. Every time the path crosses a fence, a new damage state has happened. No guessing the order. The fences tell you.

So the method needs two kinds of analysis. A uni-directional nonlinear static analysis, Uni N S A, builds the fences. That's the capacity of the pier. And a tri-directional nonlinear response history analysis, Tri N R H A, draws the path. That's the demand from the earthquake.

But wait. Why two analyses? Why not just do everything in one big dynamic run?

Because the fences belong to the pier. They don't care which earthquake comes. So you build them once, slowly and carefully, with fibres and strains. The path is different for every ground motion, and a risk study needs hundreds of them. So the dynamic runs can stay quick. Capacity once, demand many times. That's efficient!

And the method has three steps. One: choose material models that can tell the six damage states apart by their strains. Two: build the damage envelope with the static analysis. Three: run the dynamic analysis and read off the damage sequence and the damage index.

That's also the plan for this video. Materials first, then the envelope, then the index, and then we test it against real shake table experiments. Ready? Let's build it.


## C3S01_SteelTension  (starts at 00:04:10)

Quick question. If you could put a tiny strain gauge on every fibre inside a pier, how would you know it had spalled? Easy: the cover concrete's compressive strain passed its limit. That's the trick of this whole chapter. All six damage states are identified from strains. Cracking and spalling of the cover concrete. Crushing of the core concrete. And yielding, buckling and fracture of the bars.

One boundary first. Everything here is about flexure, bending. The thesis does not model shear plasticity. Shear deformation is still included, elastically, by using Timoshenko frame elements. To keep that honest, the piers must be slender: height over the largest cross-section dimension above three. And at every instant of the analysis, the shear demand is compared with the shear capacity. If shear would fail, the design is revised, following capacity design, so shear can't happen.

Why does slenderness matter so much here? Why three?

Because short, stocky piers like to fail in shear, and shear failure is sudden and brittle. It doesn't walk politely through cracking, yielding, spalling and so on. Slender piers bend first, so those six flexural damage states really do tell the story of their damage.

Here's the cast. Five existing material laws, each fine-tuned a little, without making them complicated. In tension: the Ramberg Osgood model for the bars, and the Reinhardt model for concrete. In compression: Carreira and Chu for unconfined cover concrete, Mander, Priestley and Park for the confined core, and for the bars, Ramberg Osgood up to buckling, then Dhakal and Maekawa after it. Three more models help pin down specific damage strains: Kent and Park for spalling, Zahn, Park and Priestley for crushing, and Papia, Russo and Zingone for the buckling stress.

Bars in tension get the Ramberg Osgood law, equation three point one. Originally it was written for metal alloys like stainless steel and aluminium. Look at its shape: the strain is an elastic part, stress over E s, plus a nonlinear part, epsilon p times stress over yield to the power alpha.

Why this model? Modern high yield strength deformed bars, H Y S D bars, the ones in today's piers, don't have a flat yield plateau. Old mild steel yields and then stays flat for a while. H Y S D bars curve smoothly from elastic into hardening. Ramberg Osgood draws exactly that smooth knee.

And what does yield even mean when there's no plateau? The 0.2 percent proof stress. Draw a line parallel to the elastic slope, starting at a strain of 0.002. Where it meets the curve, that's f y. Plug f equals f y into the equation, and you get exactly that: f y over E s, plus 0.002. Neat, the definition is built right in.

Here's a subtle one. Most models give stress as a function of strain. This one gives strain as a function of stress. Why would the thesis want that?

Because later we compute the buckling stress of a bar first. And the damage state is defined by a strain. With strain as a function of stress, you just plug the buckling stress in, and out pops the buckling strain. No inverting, no iterating. Very handy.

The exponent alpha controls how sharp the knee is. The thesis fits it to the ratio of ultimate to yield strength, f u over f y, in equation three point one point one.

Let's play with it. Here's alpha against f u over f y, and next to it the stress strain curve of a 500 megapascal bar. Watch what happens as I slide the ratio.

At 1.1, alpha is about 45. A huge exponent means a very sharp knee, and almost no hardening: the bar can't get much stronger than its yield. Now slide up.

At 1.55, alpha drops to about 10: a gentle knee and lots of hardening. Real H Y S D bars sit anywhere between 1.10 and 1.60. But the average for commonly available bars is about 1.27, so the thesis uses 1.25. And then alpha is 19.3817, exactly the value the thesis quotes. I checked!


## C3S02_BarBuckling  (starts at 00:09:06)

Grab a drinking straw, hold it at both ends, and push. It bows sideways and gives up. That's buckling. Now, a longitudinal bar in a pier is exactly that: a long, thin column of steel. While the cover concrete is there, the bar is held in place. But once the cover spalls off, all that holds the bar is the ties, every S v millimetres. Between two ties, the bar is on its own.

Up to buckling, the bar in compression follows the same Ramberg Osgood law, equation three point two. Just with compressive stress and strain, and it stops at the buckling stress, f b. So the whole game is: what is f b?

Background time! In 1744, Leonhard Euler worked out the load at which a straight elastic column suddenly bows: pi squared E I over K L squared. E I is the bending stiffness. L is the length. And K is the effective length factor, which depends on how the ends are held.

Divide by the bar's area. For a round bar, I over A is diameter squared over 16. So the buckling stress is pi squared E over 16, times diameter over effective length, squared. Two things make a bar safe: a fat bar, and a short effective length.

Fixed ends halve the effective length, and halving the length makes the buckling load four times bigger. Remember that factor of four. It's coming back.

Now, real ties are not rigid walls. They are steel legs, and steel stretches. So each tie acts like a spring holding the bar sideways. If the springs are stiff, the bar buckles neatly between two ties, nearly fixed at each. If they are soft, the bar pushes the ties out and buckles over several spacings at once. That's much worse.

The thesis measures this with a stiffness factor. Step one, equation three point three: gamma, the tie stiffness. Each tie leg is a spring of stiffness E A over its length: the hardening modulus of the tie steel, about three percent of E s, so 6000 megapascals, times the tie's area, over the maximum leg spacing. For circular hoops the thesis uses the core diameter in the same role. Then equation three point four compares it with the bar's own bending stiffness over one spacing: gamma times S v cubed, over E r L times I L.

Russo, in 1988, turned that factor into a slenderness multiplying factor, C c, read from a chart. This is figure three point two. I've drawn its trend: when the ties are soft, C c is small, the bar acts long. When the ties are stiff, C c climbs towards four.

Why four? Look at equation three point five, the buckling stress. It's Euler's formula from a moment ago, with the spacing S v as the length, and C c sitting right where the effective length factor was. C c equal to one is a pinned span between two ties. C c equal to four is a fixed span: there's our factor of four! And one over root C c times S v over phi L is the modified slenderness, lambda.

But here's the twist. Euler assumed elastic steel. A pier bar usually buckles after it has passed yield, when the steel is already soft. So which E do we use? The thesis uses E r L, the reduced modulus. Let me show you why it's in between.

Look at the bar's cross section at the moment it starts to bow. On one side, the bending adds compression: that steel keeps loading, along the soft curve, with the small tangent modulus E t L. On the other side, bending takes compression away: that steel unloads, elastically, with the full E s. Because the unloading side is so much stiffer, the neutral axis shifts towards it, until the two sides balance.

The result is a mixture. E r L is a weighted blend of the two, so it sits between E t L and E s. Equations three point six to three point six point three are this balance written out for a circle, with an angle theta that locates the neutral axis. And the tangent modulus comes straight from Ramberg Osgood, equation three point six point one.

Now we see the problem. f b depends on E r L. But E r L depends on f b, through the tangent modulus. Chicken and egg! So the thesis iterates, in seven steps. Get the tie stiffness. Guess E r L equals 200 gigapascals. Compute the stiffness factor, read C c, get f b. From f b, get a new E r L. Repeat until nothing changes.

Figure three point four turns this into a picture, and it's a lovely one. Take an example bar: 25 millimetres, held by 12 millimetre ties every 125 millimetres. The modulus runs along the bottom on a log scale, from 1 to 200 gigapascals. The orange curve is equation three point five: for each E r L, the buckling stress. The blue curve is equation three point six: for each f b, the reduced modulus. The bar has to satisfy both at once. So the answer is where they cross.

Watch the iteration hop towards it. Start at 200 gigapascals. At first the buckling stress comes out higher than the ultimate strength, which is impossible, so it's capped there. Then the modulus drops, and drops, until the hops close in on the crossing.

It settles at a buckling stress of about 532 megapascals, with a reduced modulus of about 14 gigapascals. Notice something surprising? The buckling stress is higher than the yield stress of 500!

So how on earth can a bar buckle above its yield stress?

Because H Y S D steel keeps hardening after yield. Its tangent modulus is small, but not zero. With some stiffness left, the bar can still resist bowing beyond f y. Steel with a flat yield plateau is different: on the plateau its tangent stiffness is zero, so it buckles the moment it yields. That difference is going to matter in a minute.

Figure three point three shows the whole family. Slenderness along the bottom, buckling stress up the side, for three strength ratios. On the right, slender bars buckle elastically, and all three curves are the same Euler curve, because elastic buckling doesn't care how strong the steel is. On the left, stocky bars buckle inelastically, above yield, and now the strength ratio matters: more hardening, higher buckling stress.

And once f b is known, the buckling strain falls straight out of Ramberg Osgood. That's equation three point fifteen, and exactly why we wanted strain as a function of stress. Told you it would pay off!


## C3S03_PostBuckling  (starts at 00:16:27)

So the bar has buckled. Does it suddenly carry nothing? No. It bows more and more, and its average compressive stress slowly falls. The thesis describes that descent with the Dhakal Maekawa model, from 2002.

But there's a catch. Dhakal and Maekawa built and tested their model with steel that has a yield plateau. For that steel, as we just saw, buckling happens right at yield. So their model takes the buckling stress equal to f y. For H Y S D bars that's wrong, because they buckle inelastically above yield. So the thesis makes one change: the descent starts at the buckling stress from the seven step iteration. The rest of the model stays as it was.

Equation three point seven has three branches. First, from the buckling strain to a strain epsilon star, the stress drops away from the tension curve, f s t, linearly in strain, until it reaches f star. Second, beyond epsilon star, it falls along a straight line with slope two percent of E s. And third, it never drops below 20 percent of f y: a buckled bar still props up a little.

Where is the corner point? Equations three point seven point one and three point seven point two. Both shrink as the bar gets more slender, S v over phi L, and as the steel gets stronger. A slender bar reaches its corner at a smaller strain, and at a lower stress. Makes sense: slender bars give up sooner. The strain ratio is kept between 7 and the ultimate strain ratio.

Here it is, calculated for a 500 megapascal bar, 20 millimetres thick, with ties every 160. Blue is tension. Red is compression. They agree until the buckling point, at about 506 megapascals.

And the salient points: the buckling point, the corner point epsilon star on the tension curve, the matching point on the compression curve, and the floor at 0.2 f y.

Why does the buckled bar carry less than a straight bar at the same strain?

Because once it bows, it's bending. Bending piles extra stress onto the inside of the curve and takes it off the outside. The inner fibres yield early and the outer ones unload. So the average stress over the section falls, even while the average strain keeps growing.

Check your understanding. Why can a high-strength deformed bar buckle above its yield stress, when a bar with a flat yield plateau can't?

Because the H Y S D bar keeps hardening after yield, so it still has some stiffness left to resist bowing. On a flat plateau the stiffness is zero, so that bar buckles the moment it yields.

Quick recap of the steel. All six damage states are read from strains. Bars in tension follow Ramberg Osgood, with alpha 19.38 for a strength ratio of 1.25. The buckling stress comes from a seven step iteration, treating ties as springs and using the reduced modulus. H Y S D bars can buckle above yield. And after buckling, Dhakal Maekawa takes over, starting from the real buckling stress. Next up: concrete!


## C3S04_ConcreteLaws  (starts at 00:19:58)

Concrete next. And concrete has a famous weakness: it hates being pulled. Its tensile strength is only about a tenth of its compressive strength. So why model tension at all? Because cracking is our very first damage state, and cracking is a tension story.

The Reinhardt model, from 1984. A straight line with slope E c up to the tensile strength f t. Then a curved, softening tail down to zero.

The pieces. Tensile strength: 0.259 times f c k to the two thirds. For M 35 concrete that's about 2.8 megapascals. The cracking strain is f t over E c, and E c comes from the Indian bridge code, I R C 112. That gives about 32 gigapascals here, so the concrete cracks at a strain of only about 86 millionths. Tiny! And the tail ends at four times that strain.

But why four? It looks suspiciously round.

Good eye. After cracking, the strain isn't really a strain any more. It's a crack opening, smeared over the length of the element. Reinhardt's crack opening law says at what opening the crack carries no more stress. Divide that opening by the mesh size used in this study, and you land at about four times the cracking strain. So four comes from the mesh, not from thin air.

One more thing. Confinement doesn't change tension: ties squeeze concrete, they don't stop it cracking. So the same tension law serves both the cover and the core.

Now compression, starting with the cover concrete, which has no ties outside it to hold it in. The thesis uses Carreira and Chu, 1985. It's built on Popovics' famous single-expression curve: one formula that rises, peaks, and falls, all in one go. And it was validated for cylinder strengths from 10 to 70 megapascals.

Watch what strength does to the shape. The weak 20 megapascal concrete has a broad, gentle peak and a long tail. The strong 60 megapascal concrete has a sharp peak and a steep fall. That's what beta does: it grows with the cube of strength, so stronger concrete is more brittle.

Small detail, big effect. Which strength goes into these formulas? The models were calibrated on cylinders crushed in direct compression. But Indian designers specify cube strength, f c k. A cube is squat, and the platens grip it, so it reads higher. Times 0.8 converts cube to cylinder. Then concrete in a bending member performs a bit below a cylinder in pure compression, so times 0.85. Together: f c p equals 0.67 f c k. Ring a bell? It's the same 0.67 in the Indian code's stress block!

Now the core, inside the ties. Here's a party trick. Squeeze a sponge in your fist and press down on it: it's much harder to crush. Concrete is the same. When you press concrete, it tries to bulge sideways. The ties resist that bulge, so they squeeze back. That sideways squeeze is the confining pressure, and it makes the core both stronger and far more ductile.

Mander, Priestley and Park, 1988, turned that into equations. Same Popovics shape again. But the peak is now the confined strength f c c p, and the strain at the peak grows five times as fast as the strength gain. Ten percent stronger means fifty percent more strain at peak. Confinement buys ductility much more than strength.

How much stronger? For a circular pier, equation three point ten point four. Feed in the effective confining pressure f l prime: half of the confinement effectiveness K e, times the volumetric ratio of ties, times their yield stress.

Let's turn the squeeze up. Grey is the cover concrete. Red is the core.

More squeeze, and the red peak climbs, and slides far to the right. And notice the root and the minus sign in the formula: the benefit grows more and more slowly. Doubling the ties doesn't double the gain.

Why that effectiveness factor K e? Isn't all the tie steel working?

Not quite. Between two hoops, the squeeze travels through the concrete in arches. The concrete outside those arches, near the surface between the hoops, gets no squeeze at all. So only the effectively confined area counts. K e is that area over the core area. Spread the hoops out, the arches get deeper, and K e drops.

Square piers, like our representative pier, are harder. A circular hoop squeezes evenly, like a belt. A square tie pulls straight between corners, so it only really pushes where bars are held by ties or cross ties. In between, the concrete arches again, now in plan as well. K e for a rectangle, the thesis's K three r, subtracts those arch areas: the sum of the clear spacings squared, over six times the core area.

And since a rectangle can be confined differently in x and y, there are two confining stresses, f M x and f M y. Mander's chart, figure three point six, turns that pair into the strength gain. When they are equal, it gives the same answer as the circular formula.

Last piece. Earthquakes don't push once, they push back and forth. So each law needs rules for unloading and reloading. Concrete follows Mander's cyclic rules. Bars follow Prager's isotropic hardening rule, from 1955: every time the bar yields further, its yield surface grows equally in tension and compression. We met these rules back in chapter two.


## C3S05_DamageStrains  (starts at 00:26:27)

The laws tell the analysis how materials behave. But we also need six alarm thresholds: the strain at which each damage state is declared. Think of six smoke detectors, each tuned to a different fire.

Here's the full set. Let's go through them, because each one has a story.

Cracking: the strain at peak tensile stress, straight from Reinhardt. Same as equation three point eight point two.

Spalling. The Carreira Chu curve has no end point, it's silent on that. So the thesis borrows Kent and Park, 1971. Their formula gives the strain where the falling branch has dropped to half the peak stress. When cover concrete has lost half its strength, it's coming off.

Crushing is more interesting. Mander's tests were pure axial compression, and they declared the core crushed when the first hoop snapped. The thesis says: that's not realistic for a pier. Two reasons.

So the thesis takes Zahn, Park and Priestley's convention from 1990. Scale the spalling strain by the same factor that confinement scales the peak strain. Remember that one plus five times the strength gain? Same factor. Crushing strain over spalling strain equals confined peak strain over unconfined peak strain. Simple and self-consistent.

Yielding: with no plateau, yield is the 0.2 percent proof point, so the yield strain is 0.002 plus f y over E s. For a 500 megapascal bar, that's 0.0045. Notice: more than double the elastic strain of 0.0025. Buckling: plug f b into Ramberg Osgood, as we saw.

And fracture. Pull a bar once in a testing machine and it stretches to about fifteen percent before it snaps. But in an earthquake, it's bent back and forth, sometimes buckled and straightened again. That's low-cycle fatigue, like bending a paperclip until it breaks. So the thesis takes a modest five percent, for every grade, every number of cycles, every tie spacing.

But wouldn't a cleverer model, one that counts cycles or strain rate, be more accurate?

Maybe! But here's the catch. The alarm thresholds must be known before the analysis, because the damage envelope is drawn from them. A limit that depends on the number of cycles is only known after the earthquake analysis has run. So it can't be used to draw the fences. The thesis is honest about it: any other model can be swapped in, as long as it gives fixed strains.

Figure three point seven puts the alarms on the curves. On the left, concrete in compression: grey cover, red core. On the right, a bar.

For M 35 concrete and 500 megapascal bars: spalling at 0.0041, crushing at 0.013. Yield at 0.0045, buckling at 0.0088, fracture at 0.05. And cracking at a minuscule 86 millionths, way too small to see on this scale. Six alarms, ready.


## C3S06_Verification  (starts at 00:30:01)

Fine-tuned models are nice. But do they work? The thesis checks them against five real columns, tested under slow, reversed cyclic pushes, by Gill, Ghee, Tanaka, and two by Bae. They're modelled in SAP 2000, with these material laws and alarm strains.

Figure three point eight shows a typical section: square or rectangular, ties around the edge bars, cross ties inside, loaded along y.

Table three point one has every input. Heights from one and a half to three metres. Axial loads up to almost 8000 kilonewtons. Concrete from 21 to 43 megapascals. And every row below is computed from the equations we've just built: buckling stresses, confined strengths, and so on.

Notice GillS3. Its steel has a strength ratio of 1.695, way above the usual. That much hardening pushes its buckling stress to 538, way above its 375 yield.

Now, I didn't want to just trust the table. So I recomputed the strains from the equations, using the table's inputs. Here's what came out. Thesis value on the left, my value on the right.

Every one matches, to the rounding! The yield strains, the buckling strains from Ramberg Osgood, Kent Park's spalling strains, the Zahn crushing strains, and Reinhardt's tensile strengths. That tells us two things. The equations as written in the thesis are the ones actually used. And now we really understand where every number in that table comes from.

Figure three point nine compares force against displacement, test against analysis. The initial stiffness matches all five within 0.82 percent. The peak strength of the first three within 1.78 percent. For the two Bae columns, the analysis overshoots the peak by about 8 and 12 percent. Still reasonable for a cyclic test.

What about how far a column can deflect before it's done? The thesis defines that as crushing of the core or buckling of the bars, whichever comes first. Only the Bae columns were pushed that far in the lab. The other three clearly had more to give, but the tests stopped.

The real Bae columns reached 5.26 and 22.15 percent more deformation than the analysis predicted. Why? In the lab, the strength faded gradually after the bars buckled. In the analysis, it drops suddenly. So the analysis calls it a day a bit early. That's the safe side to be wrong on.

And the first appearance of each damage state, cracking, yielding, spalling, buckling or crushing, lined up with what the experimenters saw. So the material ensemble passes. We can trust it to raise the alarms.

Quick check. Keep the same hoops, but space them further apart. What happens to K e, and to the confined core?

K e drops. The arches between the hoops get deeper, so a smaller part of the core is actually squeezed. Less squeeze means less extra strength, and above all, less ductility.

Recap time! Concrete in tension follows Reinhardt. The cover follows Carreira Chu, the core follows Mander, where the squeeze buys ductility. The strength used is 0.67 times the cube strength. Six alarm strains come from equations three point eleven to three point fifteen, with fracture at five percent. And the whole ensemble reproduces five real column tests. Next, we build the pier model, and then, finally, the damage envelope!


## C3S07_AnalyticalModel  (starts at 00:34:03)

Remember the bridge from chapter two: simply supported decks, sitting on bearings, on single-column piers. The deck can't pass a bending moment into the pier top. So the pier is a vertical cantilever: fixed at the base, free at the top, bending in single curvature, like a flagpole in the wind. And the soil is assumed hard and competent, so the base is fully fixed.

Inside the computer, the pier becomes a single line, a one dimensional frame element. At the top, the pier cap is a rigid link. Most of the height stays elastic. And at the base, where the moment is biggest, sits a plastic hinge of length L p. That's where all the damage will happen.

Zoom into the hinge. Its cross sections are chopped into fibres: cover concrete fibres, core concrete fibres, and bar fibres. Each fibre follows its own material law, the ones we just built. Plane sections stay plane, so from the curvature, every fibre knows its strain. And strain is exactly what our six alarms listen to.

Why go to all this trouble? Engineers often use a simple lumped hinge: one rotational spring.

Because a lumped hinge only knows moment and rotation. It has no idea what any fibre's strain is. No strains, no way to tell spalling from buckling. The thesis is blunt about it: the fibre hinge is the pivotal part of the damage envelope, and it can't be swapped for a lumped hinge.

The hinge length comes from Ning and Li, 2016, equation three point sixteen. Look at the three parts. A slice of the height, which grows with the axial load ratio. A slice of the section depth. And a bit for the bar diameter.

Why does axial load lengthen the hinge? Squeeze a pier harder, and the moment needed to yield it grows, so a longer stretch of the pier reaches yielding. And fatter bars let more strain leak down into the footing, which looks like extra hinge. For our ten metre pier, that's about 1075 millimetres at a light axial load, and 1290 at a heavier one.

One more ingredient: P delta. Here's a pier carrying a heavy deck, weight P. Push the top sideways by delta. Now the weight is no longer over the base. It's off to the side, so it adds a moment at the base: P times delta. The more it sways, the more extra moment, the more it sways. The thesis includes this in both analyses.

For shaking, the same frame model is used, plus mass at the top. Three separate masses, one for each direction: x, y, and vertical. And the ground shakes in all three directions at once. That's the tri-directional part.

How much mass? All of the superstructure. But only part of the pier's own weight: 24.3 percent for the sideways masses, and 40.5 percent for the vertical one. Why only part? Because the bottom of the pier is near the fixed base and hardly moves. Only the share that effectively rides along with the top counts. And the pier stretches vertically more evenly along its height than it sways sideways, so the vertical share is bigger.

Only one percent damping? Textbooks often use five. Why so stingy?

Because the fibres already dissipate energy, every time a hysteresis loop opens up. Adding the usual five percent on top would count that energy loss twice. And damping tied to the initial, uncracked stiffness gets too strong once the pier softens. Priestley and Grant warned about exactly that. So: keep it small.

Remember the promise: flexure only, so shear must never fail. At every time step, the shear demand along x, straight from the analysis, is divided by the shear capacity along x. Same for y. Neither ratio may cross one.

The capacity has three parts. An axial-load part: compression helps resist shear. A concrete part, which shrinks as the pier's displacement ductility grows: the more it has swayed past yield, the more cracked and weaker its concrete. That's the displacement now, divided by the yield displacement from the static push. And a tie part, the ties stitching across the shear cracks. So shear capacity is not one number. It changes during the earthquake!

Some piers carry the deck off-centre, on an eccentric cap. Then the mass sits at a distance e from the pier's axis, so shaking twists the pier and couples the directions. The damage envelope doesn't change, because it belongs to the pier itself. Only the shaking model changes: the masses move out to where the deck really is, through a rigid arm.

All of these analyses, by the way, are run in SeismoStruct, a program for nonlinear static and dynamic analysis of frames.


## C3S08_DamageEnvelope  (starts at 00:39:30)

Here's the recipe, four steps. Step one: push the top straight down until the pier fails in compression, and pull it straight up until the bars fracture. That gives the ultimate compressive and tensile strengths. Take ninety percent of each as the working range.

Step two: hold an axial load, and push the top sideways in one millimetre steps, as far as it will go. Then turn the direction by five degrees and push again. For a square, zero to ninety degrees is enough: that's nineteen directions, and symmetry gives the rest. A circular pier needs only one direction, because it looks the same every way.

Step three: do all that for at least ten axial loads. Step four: every time any fibre in any section first hits a damage strain, write down where the top is. Join those points, and you get a surface. That's the damage envelope.

Quick count: nineteen directions times ten axial loads is 190 pushover analyses, at the very least, for one pier. That's why we do the capacity side once, and reuse it.

The thesis draws the envelopes for a representative pier: 1.3 metres square, 10 metres tall. The thesis's figures are 3D surfaces, and the text has no numbers for them. So I rebuilt the method myself: a fibre section of this pier, with exactly the material laws and alarm strains we derived, and the plastic hinge. The shapes and the trends match the thesis. The exact millimetres are mine, so treat them as teaching values.

Let's slice the envelope at one axial load, the gravity load of minus 0.102 times f c k A g, and look from above. I'll use a square-root scale outwards, otherwise the cracking fence would be a dot.

Cracking first, at only a few millimetres. Then yielding, spalling, buckling, crushing, and fracture way out at the edge. Each fence is a closed loop around the pier's top.

Now look at the shape. The fences aren't circles. They're pinched along the diagonals. Spalling, for example: about 272 millimetres straight along x, but only about 184 along the diagonal.

Why would a square be weaker along its diagonal?

Because when you bend it diagonally, one corner sticks out farthest from the neutral axis. Strain grows with distance from that axis, so the corner concrete and the corner bar get hit hardest. The alarms go off sooner, and the fences pinch inward along forty five degrees. Hold that thought. It turns into a design tip at the end.

Now stack the slices for every axial load, one on top of another, and each fence becomes a surface. Here are all six, seen at an angle. Compression at the bottom, tension at the top, as the thesis draws it. Each panel has its own scale.

Look at the top row: cracking, yielding, fracture. These are tension states, and their surfaces flare out towards the bottom, where the compression is. The bottom row: spalling, buckling, crushing. These are compression states, and they shrink towards the bottom.

Why does that happen? Same pier, same strains, but the fences move.

Because axial compression pre-squeezes every fibre. To crack the concrete or yield a bar in tension, the bending first has to undo that squeeze, so the top must sway further. But for spalling and crushing, the squeeze is a head start, so less sway is needed. Tension fences expand, compression fences contract.

Same story as numbers, along the x direction. Moving left means more compression. Cracking and yielding climb. Spalling, buckling and crushing fall. Fracture climbs too, and in my simplified model it runs right off the chart once the compression gets heavy. The thesis's fuller model shows what happens next: close to the compression limit, the fracture fence swiftly turns inward. Why? Because there, the compression damage states arrive one after another in quick succession, the pier gives up very soon after, and the push ends long before any bar is stretched to fracture.

And here's the punchline of the envelope. Sort the fences by distance, for different axial loads. The order of damage is not fixed! Under axial tension, the concrete is cracked before the push even starts, the bars yield, and the pier can reach fracture without the cover ever spalling. Under heavy compression, spalling jumps ahead of yielding, and at the heaviest loads the bars may never yield at all before the core crushes.

So any method that assumes one damage order is bound to be wrong somewhere. And in an earthquake with vertical shaking, the axial load swings up and down all the time. This method assumes no order at all. It just watches which fence gets crossed. That's its real strength, and it works the same for one, two or three directions of shaking.


## C3S09_DamageIdentification  (starts at 00:44:56)

Here comes the clever bit. Now the lumped hinge is allowed back, for speed, in the dynamic runs, because the strains are already baked into the fences. The evaluation has two parts: identify which damage happened and in what order, then quantify how bad. Part one: give each damage state a number.

Cracking, 1. Yielding, 3. Spalling, 6. Buckling, 12. Crushing, 14. Fracture, 21. The least severe gets the smallest number, the most severe gets the biggest. Now, a puzzle for you. Why these odd numbers? Why not just one to six?

Because we're going to add them. A pier that cracked, yielded, spalled and buckled scores 1 plus 3 plus 6 plus 12. Twenty two. That sum is the Unique Damage Identification Number, the U D I N.

With one to six, sums collide. Cracking plus crushing would be one plus five, six, the same as buckling alone! You couldn't read the combination back. The thesis's numbers are chosen so that every combination that can really happen gives a different sum. Twenty two can only mean cracking, yielding, spalling and buckling.

Table three point two lists every damage scenario a flexure-governed pier can actually reach. Eighteen of them, plus no damage at all. And notice they come in bands. Slight in blue. Moderate in green. Extensive in amber. Collapse in red.

Let's check it live. Are all the sums different? Yes. And look at this: the largest score without collapse is 24, and the smallest collapse score is 25. The line between standing and collapsed falls exactly between 24 and 25. Beautiful!

Sharp viewers might spot something. Fracture alone is 21. But cracking plus spalling plus crushing is also 1 plus 6 plus 14, 21. A clash! Is the system broken? No. Fracture alone can never happen. A bar yields long before it snaps, and the concrete around it cracks before that. So fracture always comes with cracking and yielding. The clash is impossible in practice. Only the real scenarios need to be unique.

And the collapse rule. A pier is treated as theoretically collapsed if a bar fractures, or if the core crushes and the bars buckle, in either order. Either way, it can no longer reliably hold up the deck. Also notice spalling can appear alone, score 6, without cracking. Under heavy compression, the cover can pop off before any concrete is even in tension.

The bands get names: the Qualitative Damage Identifier, Q D I. Zero means no damage. One up to five, slight. Six up to eleven, moderate. Eighteen up to twenty five, extensive. And twenty five to forty five, collapse. Notice the gap between 11 and 18. No scenario lands there. And these names are just labels for performance levels. A different design code can rename them to suit its own objectives.

How can a pier travel from one scenario to the next? Each step adds one damage state. Figure three point fifteen draws every possible step. Damage always starts with either cracking, 1, or spalling alone, 6.

Every path through this map, stopping at any point, is one possible damage sequence. The thesis numbers them from 1 to 64: the Damage Sequence Number, D S N, in table three point three. I counted the paths, adding one damage state at a time: 64. It matches!

A little detective moment, though. Three rows of the printed table break the one-state-at-a-time rule. D S N 25 jumps from 24 to 43, which would mean crushing disappears, and D S N 29 and 30 jump from 19 to 24, swapping buckling for two other states. Those are almost certainly typos. And the three corrected routes are exactly the three missing from the printed table. So the count of 64 still stands.

For example, D S N 19: one, four, ten, twenty two, thirty six. Cracking, then yielding, then spalling, then buckling, then crushing. The classic textbook order. Remember D S N 19, it shows up in the test verification.


## C3S10_DamageQuantification  (starts at 00:49:52)

Part two. How bad is it, right now, at time i? Equation three point eighteen. And it's the heart of the whole chapter, so let's take it slowly.

Delta i is where the top of the pier is now. Delta P D S is the fence of the last damage state already crossed, measured in the same direction. Delta S D S is the next fence out. So the fraction measures how far the top has travelled from the last fence towards the next one. Zero means just crossed. Close to one means almost at the next fence.

So the damage index is the U D I N, the integer, plus that fraction, the decimal. The integer tells you which damage states happened. The decimal tells you how far the pier is into the last one. Exactly what we promised at the start.

And why the max with the previous value?

Because damage doesn't heal. The pier swings back towards the centre, the fraction gets smaller, but the spalled cover is still lying on the ground. So the index can only stay level or climb. It's a ratchet.

And why is collapse 25 or more, when the classical indices collapse at one?

Because the integer is the damage scenario itself, so the scale must hold all eighteen of them. We saw it in the table: every collapse scenario scores 25 or more, everything else 24 or less. And once collapsed, there's no next fence to travel towards, so the index is just the U D I N.

Let's watch it work. Here are the six fences at the gravity load, square-root scale again. Now an earthquake shakes the pier, and I'll trace its top. Keep your eyes on the counter.

And it settles at 22.47. Hey, that's the number from the very start of this video! Now you can read it. Twenty two: cracking, yielding, spalling and buckling. Point four seven: the pier is almost halfway from the buckling fence to the crushing fence. Extensive damage, but still standing.

Did you notice the counter jump? From about 1 straight to 4, then to 10, then 22. Since the U D I Ns aren't consecutive, the index leaps whenever a new fence is crossed. Between jumps, it creeps up slowly as the pier sways further towards the next fence.

Remember the three-fold inadequacy? Here's the fix, all in one table. The designer picks a performance objective as a preferred Q D I, which means a range of D I and U D I N. The analyst runs the tri-directional analysis and checks that the D I falls in that range. If it does, the design is done. And after a real earthquake, the inspector looks at the pier, sees cracks, spalling, maybe a buckled bar, adds up the numbers, and checks the U D I N against the same range. No strain gauges needed!

Your turn. A pier has cracked, yielded, spalled, and its bars have buckled. What's its U D I N? And has it collapsed?

One plus three plus six plus twelve: twenty two. And no, it hasn't collapsed, because collapse needs twenty five or more. That's the twenty two in our opening number. The point four seven says it's forty seven percent of the way to the next fence.

Let's recap the core idea. The damage envelope draws fences for six damage states, at every axial load. Compression pushes tension fences out and pulls compression fences in, so the damage order changes. Adding 1, 3, 6, 12, 14 and 21 gives a unique number for each of the 18 scenarios. Twenty five or more means collapse. And the damage index is that number plus the fraction of the way to the next fence, and it never goes down. Next: does it actually beat the classic Park Ang index? Let's test it.


## C3S11_TestVerification  (starts at 00:54:23)

A clever idea is worth nothing until it's tested. So the thesis takes four real piers that were shaken to destruction on shaking tables in Japan, by Nishida and Unjoh, and by Sakai and Unjoh. Let's meet them.

Three of them, N U S, N U R and N U C, a square, a rectangle and a circle, were shaken in two directions with the Kobe 1995 record. The fourth, S U C, was shaken in all three directions, with the 1983 Nihonkai Chubu record, scaled up four times. The time axis of every record was also squeezed by half, because the test piers are small models of real piers.

Wait, why would you squeeze an earthquake record in time?

Because a scaled-down model pier is stiffer for its mass, so it vibrates faster than a real pier. To shake the model the way the real quake would shake a full-size pier, you speed the record up. That's why the test times we'll see are only a few seconds.

Before counting damage, check the motion itself. For N U R and N U C, the computed sway follows the measured sway well. For N U S, they match until the biggest swing, and then the real pier starts swinging more slowly. Its period got longer, maybe because anchor bolts loosened or bars slipped at the base, which the test report doesn't mention. For S U C, it's the size of the swings that drifts apart, probably because a shaking table can't reproduce every frequency of a record perfectly.

But here's the key point: before the biggest swing, all four match well. And that's exactly when most of the damage happens.

Now draw the pier's path among its fences. For the three piers shaken in two directions, the axial load never changes, so the fences stand still. Their order is the classic one: cracking, yielding, spalling, buckling, crushing, fracture. But S U C was also shaken vertically. Its axial load swings up and down, so its fences breathe in and out all the time. The thesis shows two snapshots, at minus 0.026, when buckling is first reached, and at minus 0.002, when fracture is first reached.

Here's what the method predicts, with the time each damage state first appears, and the U D I N after it. N U S: cracking at 2.18 seconds, yielding at 2.92, spalling, buckling, and crushing, all within about a second. N U R: nearly the same. N U C: buckling and crushing wait until the second big swing, around 6 seconds.

And S U C, the one shaken in three directions. Look closely. Cracking, yielding, spalling, and then crushing before buckling! A different order. That's the moving fences at work.

Now the moment of truth. In the experiments: for N U S and N U R, spalling and buckling were seen at around 4 to 6 seconds. For N U C, around 6 to 7. Cracking, yielding and crushing were seen too, though their times weren't reported. Same damage scenario as predicted, same order, and the times are close.

For S U C: severe cracking at 7.5 seconds, spalling at 10.26, buckling at 14.41, severe spalling at 15.12, and fracture at 16.38. The core wasn't reported, so the thesis assumes that severe spalling means crushing. The method predicted spalling at about 10 seconds, the same as observed, and fracture at about 12. Same scenario. The one difference: the method says crushing came just before buckling, the test, if severe spalling is crushing, says just after.

Remember D S N 19, the textbook order? That's N U S, N U R and N U C. And S U C follows D S N 21: crushing, then buckling. The vertical shaking changed the order, and the method caught it.

Plot the index against time, and you see the jumps. N U S and N U R leap from yielding all the way to collapse during the very first big swing, at around 3 seconds. N U C reaches yielding and spalling in the first swing, then buckling and collapse in the second, at around 6 seconds. And S U C climbs in separate steps, at separate swings, until crushing and buckling arrive together near 12 seconds.

All four end at 36: cracking, yielding, spalling, buckling and crushing. Collapse. And here's why that matters for real life. After an earthquake, an inspector can't know the sequence, but they can see which damage states are there, add up the U D I N, and get the same Q D I. The field check and the analysis speak the same language.


## C3S12_ParkAngComparison  (starts at 00:59:33)

Every new method has to face the champion. For damage indices, the champion is Park and Ang, 1985. It's used everywhere. Recent studies extend it to two directions by combining the x and y indices with the square root of the sum of the squares.

Each direction's index has two parts. How far the pier swayed, compared with the most it can sway. Plus how much energy it soaked up in plastic cycles, scaled by an empirical factor beta, which depends on the slenderness, the axial load, and the reinforcement. Zero is undamaged. One is collapse. A smooth, continuous scale.

For comparison only, the thesis divides the new index by 36, the collapse value these piers reached, so both run from zero to one. The new index climbs in jumps, one jump per new damage state, and a slow creep in between. Park Ang climbs smoothly. Here's N U S. The blue curve is a sketch of the shape, because the thesis gives its values only as a figure.

Now, at about 4 seconds, the experimenters saw the first spalling in N U S. Park Ang says 0.77 at that moment. So what does 0.77 mean?

Su and colleagues calibrated Park Ang against experiments, and found which ranges of the index go with which damage. Cracking and yielding, 0.05 to 0.25. Spalling, 0.2 to 0.6. Significant spalling, 0.4 to 0.85. Buckling and fracture, 0.6 to 1.

Now drop 0.77 onto it. It hits significant spalling. And buckling and fracture. All at once! The number can't tell you which damage happened. That's shortcoming number one: the ranges overlap.

Shortcoming two: the calibrated ranges assume one damage order. But we counted 64 possible orders. For any other order, the ranges would need recalibrating, with new experiments. Shortcoming three: there's no detailed procedure for Park Ang under three-directional shaking, and no experiments to calibrate it. So it ends up specific to one structure and one kind of loading, not universal.

So the smooth scale loses. But why does a jumpy one win?

Because the integer part literally names the damage states. No overlaps, ever. It doesn't care which of the 64 orders the damage came in. And it needs no experiments to calibrate, because the fences come straight from the strains. Smoothness looked like a feature, but it was hiding the information.


## C3S13_DesignApplication  (starts at 01:02:31)

So how does a designer actually use all this? Figure three point twenty one. Pick the bridge's importance class and an earthquake intensity, and read off the target damage. Design the pier to the codes as usual. Then the new part, steps six to eight: build the damage envelope, run the three-directional analysis, get the damage index. Step nine: is it within the target? If not, revise the design and go round again. If yes, move to the next earthquake intensity.

Table three point seven gives example targets. A normal bridge may suffer slight damage in a minor earthquake, moderate in a moderate one, and extensive in a major one. An important bridge, one step better. A critical bridge, like one on a hospital route, should be untouched in minor and moderate earthquakes, and only slightly damaged in a major one. And these are just demonstration values. Any authority can write its own.

Five piers. Three come from a real metro rail project in India: CP897, rectangular, and CP847 and P921, circular. Two of them carry the deck off-centre. And two are designed for this study, for the highest zone of India's draft hazard map. SP1 is our old friend, the 1.3 metre square pier, slim, with lots of steel, 3.89 percent. SP6 is stocky, 2.6 metres, with little steel, 0.78 percent. A high axial load design against a low one.

Each pier faces twenty far-fault and twenty near-fault earthquake records, chosen and scaled with the methods of chapter four. And from the twenty results, the thesis takes the 84th percentile damage index as a reasonable estimate: a value exceeded by only about one record in six.

Here are the results. Blue for far-fault motions, red for near-fault. First, near-fault motions are harsher for every pier, which is what past earthquakes have shown too.

The three metro piers sit around 4: cracking and yielding, slight to moderate. Their target was moderate in a major earthquake, so they pass. And look at CP847. Far-fault, 1.95, but near-fault, 4.69. Why do the off-centre decks matter? Because an eccentric deck puts a bending moment at the base even when the pier is standing still, under its own weight. The earthquake starts from a head start.

Now SP1 and SP6. Far-fault: SP1 gets 10.97, moderate, and stocky SP6 only 1.93, slight. Near-fault: both jump to about 22.6. Buckling, extensive damage. And here's the twist. Under near-fault motions, stocky SP6 collapsed in three of the twenty records, while slim SP1 collapsed in only one.

Wait, why? The stocky pier barely cracked under far-fault motions. Why does it collapse more?

Because size and steel do different jobs. The big section makes SP6 stiff and strong, so small earthquakes barely touch it. But with only 0.78 percent steel, once it's badly damaged, there's little reserve left, and it softens fast. SP1's 3.89 percent steel gives it overstrength and a gentle decline. The lesson: a stocky section protects you in minor quakes, but you still need enough steel to stop collapse in the big ones.

And the sequences. The metro piers stop at cracking and yielding, or add spalling. The two study piers, when they collapse, go through D S N 19, the classic order. But look at SP1 without collapse. Sometimes cracking, yielding, spalling. Sometimes cracking, spalling, then yielding! The vertical shaking squeezes the pier harder, spalling jumps ahead of yielding, and the method sees it.

Let's collect the highlights. One: the method assumes no damage order and needs no experimental calibration, yet it's far cheaper than a full 3D finite element model. Two: it works for one, two or three directions of shaking. Three: the Q D I names are flexible. Any design code can redefine them.

And a bonus. Remember the fences pinching in along the diagonals? Just looking at the envelope tells you the section's weak direction. The thesis suggests a fix: put extra bars in the corners to delay fracture along the diagonal, and round off the sharp corners to delay spalling. The envelope isn't just a measuring tool. It's a design tool.

One last thing, and it's the bridge to chapter four. Modern design is moving to probability. To draw a fragility curve, you need a plain yes or no from every analysis: was this damage state reached or not? And the final U D I N gives exactly that, for every state at once. Chapter four opens with a quote from Newmark and Rosenblueth: in dealing with earthquakes, we must contend with appreciable probabilities that failure will occur in the near future. So next time, we stop asking only how damaged, and start asking: how likely?

Pick one. Under near-fault shaking, which pier collapses more often?

Option b, the stocky S P six. Its big section makes it stiff and strong, so small earthquakes barely touch it. But with only zero point seven eight percent steel, there's little reserve once it's badly damaged.

Chapter three in one breath, well, a few breaths. The method was checked on four real shake-table piers: same damage, same order, close timings. When the shaking went three-dimensional, the order changed, and the method caught it. Park Ang can't tell overlapping damage apart, assumes one order, and has no 3D calibration. The new index slots straight into a design loop. Near-fault motions hurt more, and enough steel keeps a damaged pier standing. And the final U D I N is a ready-made yes or no for every damage state. See you in chapter four, where we turn damage into risk!
