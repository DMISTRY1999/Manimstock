# Bridge Pier Thesis Chapter 2 Review of Literature: narration script


## C2S00_Opening  (starts at 00:00:00)

Welcome to Chapter Two! Here's a question to chew on. Suppose tomorrow you had to design a bridge pier that must survive an earthquake nobody has seen yet. Where would you even start? By the end of this chapter, you'll know. This is the review of literature, the longest and broadest chapter, and it's where we build almost every tool the rest of the thesis uses.

The chapter opens with a quote from Socrates: the only true wisdom is in knowing you know nothing. It is a reminder that true learning begins with recognising the limits of existing knowledge. A literature review is exactly that: a careful map of what is known, and an honest list of where the gaps remain. Those gaps then become the objectives of the study.

Here's what you'll be able to do by the end of this lecture. Seven things. Some are history, some are hazard, some are modelling, and the last few are the maths of risk. Take a second to read them, because each one is a tool we'll use again in Chapters Three to Five.

Section two point zero, the overview. The understanding that an earthquake imposes displacement on a structure, which we built carefully in Chapter One, led to design methods that make sure the structure has enough displacement capacity. And that, the thesis says, requires a closed-loop design procedure with five steps.

Step one, earthquake hazard assessment: characterise the potential, expected earthquake intensities at the site. These intensities are what we design for.

Step two, linear structural analysis: with those intensities, estimate the design demands on each member, the moments and shears, so the design can begin.

Step three, design and detailing: give each member enough capacity against the demands from the linear analysis, and detail its reinforcement.

Step four, nonlinear structural analysis: now check honestly. Analyse the designed structure with its real nonlinear behaviour, under the expected intensity of shaking, and evaluate its performance.

Step five: revise the design and detailing of the members, until the overall performance satisfies the performance objectives.

And then, the loop closes. Revision sends us back to design and detailing, and we go around again.

Why can't one pass of linear analysis and design be enough?

Because the linear analysis assumes the structure remains elastic, and we have just decided, in Chapter One, to let it be damaged. The moment it yields, the linear numbers stop describing reality. Only a nonlinear analysis can tell us how the designed structure really behaves. And if that behaviour is not good enough, the design must change, which means another pass. That is why the procedure is a loop. Remember this loop: Chapter Five of the thesis is about making it converge in as few turns as possible.

Here is the plan. We start with how earthquake-resistant design itself has evolved. Then the lessons learnt from bridges that failed in past earthquakes. Then the bridge design Standards of six countries. Then the three big technical pillars: hazard, structural performance, and risk. And finally the gaps, the objectives and the scope of the thesis.

One small naming note. Documents for design go by many names: design standards, codes of practice, design specifications, manuals, guidelines. For readability, the thesis calls all of them a Standard, with a capital S. We will do the same.


## C2S01_SevenAttributes  (starts at 00:03:42)

Section two point one. Imagine you could order the perfect earthquake-proof structure from a catalogue. What would the spec sheet say? Strong? Sure. But strong alone isn't enough, and by the end of this section you'll see why. The thesis's answer, in Figure two point one, is a list of at least seven attributes.

Good configuration. At least a minimum initial lateral stiffness. At least a minimum lateral strength. Adequate lateral deformability. Sufficient ductility. A preferable collapse mechanism. And a minimum required energy dissipation capacity.

Where did this list come from? From reconnaissance after past earthquakes: engineers visiting damaged structures and asking why one survived and another did not. Each attribute turned out to play a critical role in the overall earthquake-resistant capacity. Let us see each one on a force-displacement graph, because that graph is where five of them live.

Stiffness is the initial slope of the curve: how much force it takes to push the structure by a unit displacement while it is still elastic. Too little stiffness, and even small earthquakes and everyday loads cause large, uncomfortable movements.

Strength is the height of the curve: the largest lateral force the structure can resist. Too little strength, and the structure starts yielding under modest shaking.

Deformability is how far the curve reaches to the right: the largest lateral displacement the structure can sustain before it can no longer carry its loads. Since an earthquake imposes displacement, this attribute is the one that decides survival.

Ductility is not the same as deformability. Ductility is a ratio: the ultimate displacement divided by the yield displacement, mu equals delta u over delta y. It measures how far the structure can go beyond yielding, in units of its own yield displacement. A very flexible but brittle structure can have large deformability and tiny ductility.

Now cycle the structure back and forth, as an earthquake does. Once it yields, the force on the way back does not retrace the path on the way out. The curve makes a loop, called a hysteresis loop.

The area inside each loop is energy: the work done on the structure that is not given back. It is turned into heat, cracking, crushing and yielding. Add up all the loops and you get the hysteretic energy dissipated. The more energy a structure can dissipate without collapsing, the more earthquake it can absorb.

Why is dissipating energy good, if it means damage?

Because the earthquake keeps feeding energy into the structure while it shakes. Energy that is not dissipated stays in the structure as motion, which means larger and larger swings. Controlled yielding, in places we choose, converts that energy into heat. So the aim is not to avoid all damage, but to make the damage happen in the right places, and to make it dissipate a lot of energy before anything breaks.

A collapse mechanism is the pattern of plastic hinges that finally turns the structure into a mechanism. Compare two frames. On the left, hinges form only at the top and bottom of the ground-storey columns. All the sway concentrates in one storey, and very little energy is dissipated before collapse. On the right, hinges form at the beam ends and only at the column bases. The whole height participates.

The thesis defines it precisely: a collapse mechanism is preferable only when it maximises the lateral deformability and the energy dissipation capacity, without changing other design parameters. For a single-column bridge, there is essentially one choice: a flexural plastic hinge at the base of the pier, and everything else stays elastic.

Good configuration means simple structural geometry, a suitable structural system, direct load paths and adequate redundancy. It cannot be computed; it must be chosen at the start.

So the seven split into two groups. Configuration and collapse mechanism are not numbers. The other five are quantifiable, and can enter the design calculations. The thesis concludes: start with a good configuration, include all the quantifiable attributes in the calculations, along with the free-body diagram of the preferable collapse mechanism, and you can expect an ideal design. Keep these seven in mind, because the history of design methods we look at next is the story of adding them, one by one.

Quick recap. Seven attributes make an ideal earthquake-resistant structure. Strength alone isn't enough: it has to deform, stay ductile, collapse in the mechanism we choose, and soak up energy.


## C2S02_Evolution  (starts at 00:08:55)

Engineers didn't get earthquake design right the first time. Not even close. Almost every big earthquake exposed a blind spot, and the next design approach was the fix. So let's time travel. Each new approach answered the failures of the previous one, and each added one more of our seven attributes into the calculation.

Here is the timeline we will walk along.

In the early twentieth century, structures were designed to resist earthquakes elastically, without damage. The design relied only on the initial lateral stiffness to resist the lateral forces, so it is called stiffness-based design. It produced stocky members: stiff, and inherently strong structures. But they were expensive, because of the large amount of material.

The response was strength-based design, later called force-based design. Structures were designed for a specified minimum lateral force, much lower than the elastic force they would feel if they stayed elastic. Now two parameters entered the design: initial stiffness and minimum lateral strength. And the philosophy changed. Damage to structural and non-structural components became acceptable during strong shaking, as long as collapse was prevented. This is the damage-permitted-no-collapse philosophy we met in Chapter One, which made structures much more economical.

But in the middle to late twentieth century, several structures collapsed in strong earthquakes, and the cause was brittle failure of structural elements. Look at what can go wrong in a force-based pier.

If the pier's flexural strength is higher than its shear strength, then before the pier can form a ductile flexural hinge, it fails in shear: diagonal cracks, sudden loss of strength, no warning. All the deformability and ductility we were counting on never shows up. Capacity design was invented to make this impossible.

Capacity design has two ideas. The first is called intra-member strength hierarchy, meaning a hierarchy of strengths inside one member. Suppose the pier forms its flexural hinge at the base. The largest moment that hinge can really develop is its overstrength moment, M o: the nominal moment capacity M n times an overstrength factor phi o, which accounts for steel being stronger than specified and for strain hardening. For a cantilever pier of height H, the shear that comes with that moment is M o over H. So we design the shear capacity to be at least this overstrength-based shear demand. Then shear can never fail first.

Why use the overstrength moment, not the moment from the analysis?

Because the force from the analysis was deliberately reduced, by the response reduction factor R. It does not describe what actually happens. When the earthquake comes, the hinge will develop its real flexural capacity, and a bit more, because real steel is stronger than specified and hardens as it strains. That real moment is what drives the real shear. And since shear failure is brittle, giving no warning, we design against the true maximum shear, not the reduced one.

The second idea is inter-member strength hierarchy, a hierarchy between members. Proportion the flexural capacities of adjoining members, for example the pier and the foundation, so that damage can occur only in the members and locations we anticipate. In our bridge: the foundation, the bearings and the deck are made stronger than the overstrength of the pier, so the hinge can only form in the pier. This is the rule we saw at the end of Chapter One, now with its proper name.

In the last decade of the twentieth century came displacement-based design. Since earthquakes impose displacement, why not start from displacement? This approach determines the design lateral force from the expected displacement capacity, or from related quantities such as the plastic rotation capacity of the critical elements. Deformability now enters the calculation quantitatively, along with stiffness and strength.

Here is one well-known version, Priestley's direct displacement-based design, as background. Choose the target displacement the structure can safely reach. From the ductility at that displacement, estimate an equivalent viscous damping. Read the effective period that produces this displacement from a damped displacement spectrum. Convert the period to an effective stiffness, K eff equals four pi squared m over T eff squared. And the design base shear is simply K eff times the target displacement. Notice the logic runs backwards compared with force-based design: displacement first, force last.

The primary goals are to limit plastic deformations in the structural elements to acceptable levels, and to guarantee enough global displacement capacity for the displacement demands of the earthquake. Recent studies even bring the desirable collapse mechanism into the calculation, through what is called the theory of plastic mechanism control.

And looking ahead, energy-based design. Here the design force comes from the energy dissipation capacity of the structure. As background, here is the energy balance behind it: the energy the earthquake puts in, E I, is shared between kinetic energy, energy dissipated by viscous damping, recoverable elastic strain energy, and hysteretic energy dissipated by yielding. Energy-based design aims to ensure the anticipated inelastic behaviour, to limit the energy demand in critical elements to safe thresholds, and to make sure the structure has enough deformability and a minimum energy dissipation capacity.

Each stage in this evolution added one more attribute, to improve safety under strong shaking. Stiffness, then strength, then hierarchy, then deformability, and now energy.

Quick recap. From stiffness, to force, to capacity design, where we choose where the damage goes, to displacement, and now energy. Every step added one more attribute.


## C2S03_PerformanceBased  (starts at 00:15:24)

Design approaches evolved, and so did the philosophy behind them. We already accept that a bridge may be damaged in a big earthquake, as long as it doesn't collapse. But that raises two very awkward questions.

If damage is permitted, what is the acceptable level of it? And, is it the same for all structures, and for all categories of a structure?

The refined philosophy that emerged in the nineteen nineties expects a normal structure to resist frequent, minor shaking without any damage to structural or non-structural elements. Occasional, moderate shaking without significant damage to structural elements, but with some damage to non-structural ones. And rare, major shaking with damage to structural elements, but no collapse.

This is now widely known as performance-based earthquake-resistant design, P B E q R D.

Does 'performance-based' mean performance is a number in the design?

No, and the thesis makes this point in a footnote. The term performance-based does not mean that performance is used as a quantity in the design calculations, the way stiffness is in stiffness-based design, or displacement in displacement-based design. The design approaches are still the ones we just saw. What changes is that the target values of the five quantifiable attributes can now be modified, depending on a specific performance objective.

Section two point one point one fixes three terms, because the literature uses them in contradictory ways. A performance definition, also called a performance measure, is a metric: the thing we measure performance by. Damage, downtime, economic loss, fatalities.

A performance level is a technical threshold that must not be exceeded. The states of damage, slight, moderate, extensive, are performance levels. So is the time needed to retrofit: one to three days, four to ten, ten to thirty.

And a performance objective is a philosophical target: for example, slight damage in a bridge under a moderate-level earthquake. It ties a performance level to a level of earthquake intensity.

Table two point one makes this concrete. The performance definition is economic loss, in rupees, with four performance levels across the top: under one lakh, one to ten lakh, ten lakh to one crore, and above one crore. Down the side, six qualitative levels of earthquake intensity, from negligible to extreme.

Now the objectives. For a Normal bridge: negligible shaking may cause less than a lakh of loss. Minor shaking, up to ten lakh. Moderate shaking, up to a crore. And major shaking may cause more. A diagonal.

For an Important bridge, the same diagonal shifted down by one row. It must keep losses under a lakh even in minor shaking, and only in severe shaking may the loss exceed a crore.

And for a Critical bridge, shifted down once more. Losses stay under a lakh up to moderate shaking, and only extreme shaking may cause the largest loss.

The whole table is the set of performance objectives. The more important the bridge, the rarer the earthquake must be before a given level of loss is accepted.

Different Standards use these words differently, and sometimes in opposite ways. Table two point two lines them up. Look at the last row: Canada calls the technical threshold a performance criterion and the target a performance level, the exact reverse of this thesis. And the United States' AASHTO calls the threshold a performance objective. So whenever you read a Standard, translate its words into the thesis convention: performance level for the threshold, performance objective for the target.

Soon after this philosophy was born, it was understood that separating earthquakes into frequent, occasional and rare, quantitatively, needs probabilistic tools, because of the high uncertainty involved. But practical design needs simple procedures, free from probability. So from the beginning of the twenty-first century, research focused on three things.

These three pieces combine into probabilistic performance-based design, also called risk-based earthquake-resistant design. That is the path of this thesis, and the thesis notes that descriptive risk-based design procedures are not well explored for bridges with single-column piers. Meanwhile, the Standards took a simpler path: deterministic performance-based design, with simplified quantitative checks and prescriptive provisions. Sections two point three to two point six will look at each piece in detail.

Check your understanding. Performance-based design comes in two flavours. What is its probabilistic form called, and which flavour do the Standards actually use?

The probabilistic form is risk-based design, and that's the road this thesis takes. The Standards keep to the simpler, deterministic form.

Quick recap. Performance-based design asks how much damage is acceptable, and for which bridge. Its probabilistic form is risk-based design, the path of this thesis, while Standards take the simpler deterministic path. Next up: what real earthquakes did to real bridges.


## C2S04_LessonsTop  (starts at 00:21:03)

Section two point two, and fair warning: this one has some dramatic footage, at least in our drawings. Every rule in a bridge design Standard has a story behind it, and usually that story is a bridge that failed. This section reviews the key failures of bridges and bridge components in past earthquakes, limited to the kind of bridge this thesis studies. These lessons became the basic design and detailing checks that were added, one by one, to bridge Standards worldwide, whatever design method is used.

The failures are grouped by the component that failed: the superstructure, the bearings, the substructure, the foundation, and the soil itself. We go from the top of the bridge down to the ground. Real photographs of these failures are in the thesis, in Figures two point two to two point twelve; here we rebuild each one as a simple animation, so we can see why it happened.

The superstructure is the component that carries the traffic, so damage to it is always avoided; it is designed to stay essentially elastic. In rare cases it is deliberately made the weak link, when repairing the substructure would be much harder and the traffic is light. A simply-supported deck does not even feel moments from the sway of the piers, so it has no reason to be damaged in bending. But it can still fail, by falling off its supports. There are three ways.

Picture two neighbouring parts of a bridge that vibrate as separate units along the length of the bridge: one on short, stiff piers, one on tall, flexible piers. Their fundamental natural periods are different. Here, nought point nine seconds and one point five five seconds.

When the ground shakes, the two units do not move together. Sometimes they swing the same way, in phase, and sometimes in opposite directions, out of phase. Watch the number on top: the relative displacement between the two units keeps changing, and out of phase it is largest, close to the sum of both movements.

Now, a deck resting on a narrow seat has only a few centimetres of support. If the out-of-phase relative displacement is larger than the seat, the deck slides off and falls. That is what happened to the Nishinomiya-ko bridge in the nineteen ninety-five Kobe earthquake, in Figure two point two. So an adequate seat width is a simple but essential check to keep the massive superstructure from unseating along the bridge.

Why does the out-of-phase case govern, not the in-phase case?

Because in phase, both units move the same way, so the distance between them hardly changes. Out of phase, one moves left while the other moves right, and the gap changes by the sum of the two displacements. With different periods, the two units keep drifting in and out of step, so out-of-phase moments are guaranteed to happen during long shaking. The seat must survive the worst of them.

The same thing can happen across the bridge. Here is a plan view, looking down on a pier cap with two deck ends sitting on it. If the two vibration units have different periods in the transverse direction, the same asynchronous vibration occurs, and a deck can slide sideways off the cap.

The cure: lateral restrainers on both sides of the superstructure, cast monolithically with the pier cap or the abutment, sometimes called shear keys. Now the deck can move only a little sideways before the restrainer stops it. A bridge on Route five in the twenty ten Chile earthquake lost its deck in exactly this transverse way, in Figure two point three.

Third: pounding. With asynchronous vibration, and especially with skew spans, adjacent spans can hit each other. Each impact damages the deck ends, and the hammering can push a span off its seat. The Puente Los Echevers bridge, in the twenty ten Chile earthquake, collapsed this way, in Figure two point four.

This again highlights the first of our seven attributes: good configuration, with straight spans rather than skew ones, and similar natural periods for adjacent units. When the configuration is bound to be complex, earthquake protection devices can be used. For example, shock transmission units, S T U s.

How can a Shock Transmission Unit allow movement and also lock the spans?

It works like a car seat-belt, or a syringe with a tiny hole. A slow movement, like thermal expansion over a day, lets the fluid inside flow through the small opening, so the device offers almost no resistance and the deck breathes freely. A sudden movement, like an earthquake, tries to push the fluid faster than it can flow, so the device locks. The adjacent spans are then tied together and vibrate as a single unit, which completely removes the chance of pounding.

Section two point two point two, bearings. Under daily loads, bearings let the superstructure breathe, expanding and contracting, while passing its forces down to the substructure. In strong shaking, bearings cannot transfer the huge inertia forces, so separate longitudinal and lateral restrainers do that job, and also stop unseating. But under mild to moderate shaking, bearings are sometimes designed to pass the inertia force on, without damage.

That is only possible if the bearing is properly anchored, to both the superstructure and the substructure. Without anchors, friction alone holds the bearing. When the inertia force exceeds friction, the bearing walks out from under the deck, and the deck can unseat even in moderate shaking. In the two thousand and one Bhuj earthquake in Gujarat, the Surajbadi bridge showed exactly this: unanchored bearings displaced, and the unrestrained deck was damaged, in Figure two point five.

With anchor bolts into the deck above and the pier cap below, the force has a path, and the bearing stays put.

Quick recap. The deck should stay elastic. Give it enough seat so it can't fall off, and lateral restrainers so it can't slide off sideways. Shock transmission units lock the spans together only when it shakes, so they don't pound. And anchor the bearings, so the force has a path.


## C2S05_LessonsBottom  (starts at 00:27:36)

Section two point two point three, the substructure, and this is the star of the whole thesis: the pier. Here's the twist. Of all the components, the substructure is the one we deliberately design to take most of the damage in strong shaking. But the mode and the severity of that damage must be anticipated in the design. The preferred mode is a flexural hinge at the base of the pier when the deck sits on bearings, and at both the base and the top when the deck is built integrally with the pier.

Why two different answers? Look at the moment diagram under a sideways force at the top. A pier on bearings is a cantilever: the moment is zero at the top, where the bearing cannot hold a moment, and largest at the base. A pier built into the deck is restrained at both ends, so it bends in double curvature, with large moments at both ends. Hinges form where moments are largest. Getting that hinge, and only that hinge, needs four basic detailing checks. Each one was learnt from a collapse.

Lesson one: curtail the longitudinal bars at proper locations. Designers often stop some of the longitudinal bars partway up a pier, because the moment from the analysis drops off with height. In the Hanshin expressway in Kobe, nineteen ninety-five, bars were cut off too early.

Here is the moment demand along the height, a triangle, and the moment capacity of the section, which drops in a step where the bars stop. The step sits very close to the demand line. Remember, the hinge at the base will develop its overstrength, so the real demand line is steeper and higher than the design one.

When the real demand line crosses the reduced capacity just above the cut-off, a plastic hinge forms at mid-height. And at mid-height the transverse reinforcement was never designed for a hinge: there is not enough confinement to survive it. The piers of the Hanshin expressway failed at mid-height and the whole viaduct toppled, Figure two point six. So: curtail bars only where even the overstrength demand stays below the reduced capacity, so the hinge forms where we want it.

Lesson two: give the longitudinal bars an adequate development length into the footing. A bridge pier on the Route two ten, Route five separation collapsed in the nineteen seventy-one San Fernando earthquake, Figure two point seven. Its bars went straight into the pile cap, with no bend, and not deep enough.

Why does a bar need a 'development length'?

A bar holds on to concrete only through bond, the grip along its surface. The force a bar can pass to the concrete equals the bond stress, times the bar's perimeter, times the embedded length. For the bar to reach its full yield force, f y times its area, that length must be long enough: L d equals f y times the bar diameter, over four times the design bond stress. With too short a length, the concrete lets go before the steel yields, and the bar simply slides out.

Without enough length or a bend, the strong shaking pulled the bars smoothly out of the cap, and the pier lost its connection to the ground. With a ninety degree bend and the full development length, the bar yields long before it can pull out.

Lesson three: provide enough transverse reinforcement, the ties or hoops, along the whole height of the pier. Piers with enough longitudinal steel, properly detailed, still failed in brittle shear because their ties were too far apart, as on the I ten freeway in the nineteen ninety-four Northridge earthquake, Figure two point eight.

Why do ties matter so much? As background: the shear capacity of a reinforced concrete section, V n, is the contribution of the concrete, V c, plus the contribution of the ties, V s. V s equals the tie area times its yield strength times the effective depth, divided by the spacing s. Each tie crossing a diagonal crack holds it closed. Wide spacing means fewer ties cross each crack, so the shear capacity is small, and the pier fails in shear before it can bend.

And here is the worst part. After the shear failure, the piers often collapsed under the gravity load alone, as at the I one eighteen Mission Gothic undercrossing. That is why shear failure was recognised, already in the nineteen seventies, as an undesirable mode of damage.

Lesson four is subtler. Some piers had enough ties, spaced uniformly along the height, and they still failed in shear, right inside the plastic hinge region, as in a bridge in the nineteen seventy-one San Fernando earthquake, Figure two point nine. Why there?

Two reasons, and both get worse as the hinge works harder. First, a higher shear demand: the hinge develops its overstrength moment, larger than the design moment, and the shear rises with it. Second, a lower shear capacity: in the hinge, wide flexural cracks open and close with every cycle, and the rough faces of the cracks get ground smooth. The concrete's shear contribution relies on those faces locking together, called aggregate interlock, and it fades with ductility. The two curves cross, and the hinge fails in shear.

The fix is closely spaced transverse reinforcement in the plastic hinge region, designed for the overstrength shear with a reduced concrete contribution. This is ductile detailing, and these observations, together, led to capacity design and the intra-member strength hierarchy we met earlier.

If a pier is designed with all these checks, the preferred mode really happens. A pier of the Ruffner Avenue overcrossing in the Northridge earthquake formed a flexural hinge at its base: cover concrete spalled, but the core stayed confined, the bars held, and the pier stood, Figure two point ten. Damage, but no collapse.

Section two point two point four, foundations. Foundations are designed to pass all the forces to the soil without being damaged. The main reason is access: after an earthquake, it is very difficult to reach a damaged foundation to repair it. Open foundations on competent soil, and well foundations on soft soil, have generally performed well. Pile foundations have not always.

In the nineteen ninety-five Kobe earthquake, pile heads, just below the pile cap, were severely damaged, Figure two point eleven. Some piles had their bars pulled out of the cap, because the development length was too short. Others had enough bars, formed plastic hinges at the head, and then failed in shear, because there were too few ties in that hinge region. These are exactly the same failure modes as in piers. So piles need the same design and detailing checks.

Section two point two point five, the soil. The most severe soil-related bridge failures are caused by liquefaction. The Showa bridge in the nineteen sixty-four Niigata earthquake, and the Lo Gallardo bridge in the nineteen eighty-five Chile earthquake, both collapsed because the soil liquefied, the foundations and piers settled by different amounts, and the spans fell, Figure two point twelve. What is liquefaction? Let us build it from scratch.

A saturated loose sand is a skeleton of grains with water in the gaps. The weight above, the total stress sigma, is shared between the water pressure u and the grain-to-grain contact stress, called the effective stress, sigma dash, equal to sigma minus u. And here is the key: sand has no glue. Its shear strength comes only from friction between grains, tau f equals sigma dash times tan phi dash. No effective stress, no strength.

Now shake it. Loose grains want to pack down into the gaps. But the shaking is fast, and the water cannot escape in time. So the load shifts from the grains to the water: u rises, and sigma dash falls. If u rises until it equals sigma, the effective stress is zero, the shear strength is zero, and the sand behaves like a heavy liquid. That is liquefaction.

On liquefied soil, foundations lose support and sink, tilt and slide, each by a different amount. The spans lose their seats and fall. Beyond liquefaction, local loss of bearing capacity has also brought bridges down. The lesson: investigate the local site conditions, including the liquefaction potential, before designing a bridge. Keep this in mind, because this thesis assumes hard rock, so soil failures are outside its scope.

Quick check. In a strong earthquake, where do we want a single-column pier to take its damage? Four options on the screen.

Option b, a ductile flexural hinge. Shear failure is sudden and brittle. Foundations are never meant to be damaged. And the bearings are what keep the deck on the pier.

Quick recap. The pier should take the damage as a ductile bending hinge, never a brittle shear failure, and good detailing makes that happen: bars curtailed and developed properly, and enough ties, especially in the hinge. Foundations must stay undamaged. And soil failures are real, but this thesis sits on hard rock.


## C2S06_Standards  (starts at 00:37:26)

Section two point three. Six countries, six rule books, one question: how safe is safe enough? Spoiler: they don't all agree, and the way they disagree is exactly why this thesis exists. Let's see how the bridge design Standards put all these ideas into practice.

Table two point three lists them. India, with IRC, RDSO and the Bureau of Indian Standards. Europe, with the Eurocodes from CEN. The United States, with AASHTO and California's CALTRANS. Japan, with the Japan Road Association. New Zealand, with NZTA and NZS. And Canada, with CSA. The thesis refers to each by the name of its publishing organisation.

To estimate the earthquake demand, every Standard prescribes four basic elements: earthquake zones or contours, return periods, soil classification, and design response spectra. Hazard assessment provides the numbers. Countries use different hazard assessment techniques, but represent these four elements in much the same way. And all six Standards are built on the concept of uniform hazard, which we will define properly in section two point four point two.

All the Standards today use damage, directly or indirectly, as the basis of their performance levels. But they measure it at different levels. At the material level, as a strain in a fibre of steel or concrete. At the section level, as curvature. At the member level, as rotation of the hinge. And at the structure level, as displacement at the top. These four are linked: strain builds curvature, curvature over the hinge length gives rotation, and rotation times the height gives displacement.

Table two point four says at which earthquake intensities each Standard's performance levels must be achieved. India, and AASHTO in the United States, set only a displacement-based no-collapse check, at a single level, the maximum considered earthquake in India and a one thousand year return period in AASHTO. CALTRANS checks displacement ductility at two levels. JRA, rotation ductility at two levels. CEN, NZS and NZTA work like CALTRANS, but at three levels. Only Canada's CSA measures damage by material strain, at three levels.

Now, by current convention, the distinguishing feature of performance-based design is setting multiple performance objectives at multiple levels of intensity. So the thesis concludes that the current versions of the Indian Standards and AASHTO do not follow conventional performance-based design. Notice what that means for India in particular: a single, deterministic check.

Table two point five collects the rules for the nonlinear analysis that checks performance. The Indian Standards have no such provisions. CEN and CSA let you choose between nonlinear static analysis, N S A, and nonlinear response history analysis, N R H A, depending on how critical the bridge is; all the others require N R H A for every bridge. The minimum number of ground motions ranges from three to eleven. Every Standard except CEN asks for near-fault effects and for scaling of the ground motions. CALTRANS wants a site-specific target spectrum; the others use their own Standard spectrum. And all of them recommend using all three components of the ground motion, two horizontal and one vertical. Hold on to that last point: it is the reason this thesis does tri-directional analysis. We will learn what N S A, N R H A, and ground motion scaling are in section two point five.

Standards sort bridges into categories, like Normal, Important and Critical, using three broad criteria: the hazard at the site, which is the natural threat; the vulnerability of the bridge, meaning how robust its structural system is; and the exposure, meaning the likely loss to the natural and built environment if the bridge is disrupted. Table two point six shows how each Standard uses them. Only AASHTO and CSA include the hazard, quantitatively. Most include vulnerability qualitatively, but CSA does it quantitatively. And all except AASHTO include exposure, qualitatively.

Some Standards go one step further and state an acceptable absolute collapse risk, in Table two point seven. Several of them do it through a number called the reliability index, beta. Let us learn what beta is, because the conversion is simple and powerful.

Define a safety margin g, equal to the resistance R minus the load effect S. Failure means g less than zero. Because R and S are uncertain, g has a probability distribution, here a normal distribution with mean mu g and standard deviation sigma g. The reliability index beta is how many standard deviations the mean sits above zero: beta equals mu g over sigma g. And the probability of failure is the red tail below zero, which for a normal distribution is capital Phi of minus beta, where capital Phi is the standard normal cumulative distribution function.

One more tool. If the annual probability of failure is P one, the probability of at least one failure in n independent years is one minus one minus P one, to the power n. With these two tools, we can check the numbers in the Standards ourselves.

CEN, the Eurocode, gives reliability indices for a fifty year reference period: three point three, three point eight and four point three for bridge classes one, two and three. For class two, beta three point eight gives capital Phi of minus three point eight, about seven point two times ten to the minus five, which is the zero point zero zero seven percent in fifty years that the thesis lists.

AASHTO's commentary uses beta three point five for a seventy-five year design life. That is about two point three times ten to the minus four in seventy-five years. Converted to fifty years, it becomes zero point zero one five percent, exactly the value in the table.

CSA uses an annual reliability index between two point five and four point zero. Beta two point five is an annual probability of about zero point six percent, which compounds over fifty years to nearly twenty-seven percent!

and beta four is about zero point one six percent in fifty years. That is the range of zero point one five to twenty-six point seven six percent in Table two point seven: an enormous range to use in design.

Here is the full table. India, CALTRANS and Japan are silent about acceptable risk. And for the others, the thesis points out that it is unclear whether these values even apply to earthquake design: the AASHTO value is only for basic loads other than wind and earthquake, and the Eurocode and CSA values are general. New Zealand's NZS states an earthquake collapse risk between zero point zero zero five and zero point five percent in fifty years, for any type of structure. The thesis also reminds us that the acceptable value depends on social, economic, political, historical and cultural factors.

Finally, an important observation. All six Standards follow the concept of uniform hazard: every site is designed for the intensity with the same chance of being exceeded. But it has gradually been understood that uniform hazard does not always give uniform risk, because structural capacities vary from bridge to bridge, and the shape of the hazard curve varies from region to region. For example, a study of buildings in France found an average collapse risk of zero point zero four five percent in fifty years. But in Paris, a low-seismicity region, it was zero point zero zero one five percent, and in the Pyrenees, a high-seismicity region, zero point four percent.

For the sake of argument, suppose the acceptable collapse risk is zero point five percent in fifty years. All three are within the limit, so all are acceptable. But look: the risk across the country differs by a factor of more than two hundred and fifty. Buildings in Paris are far safer than they need to be, which means material was spent where it was not needed. This is why the thesis argues for a target lower bound as well, as we saw in section one point two point one: a band, not just a ceiling.

Why does uniform hazard fail to give uniform risk?

Because risk is not the hazard at one point. Risk combines the whole hazard curve with the fragility of the structure. Design fixes just one point of the hazard curve, for example the intensity with a twenty four seventy-five year return period. But collapse can be caused by every intensity, so the risk integrates over all of them, and that depends on how steeply the hazard curve falls at that site. On top of that, prescriptive rules give each bridge a different real capacity. Two sites with the same design intensity can therefore end up with very different risk. We will see this integral precisely in section two point six.

And so the conclusion of this section: across six countries, the existing Standards practise deterministic performance-based design, and they do not account for earthquake risk-based criteria, especially uniform risk-based criteria. That is the gap this thesis fills.


## C2S07_DEHA  (starts at 00:47:29)

Quick question for you! You're designing a bridge pier. How hard will the ground shake under it? Nobody knows the next earthquake. So how on earth do engineers pick a number? That's section two point four, earthquake hazard assessment, and it's one of my favourite parts! It gives the demand for design, and later it's one of the two ingredients of risk.

There are two systematic approaches. Deterministic earthquake hazard assessment, D E H A, the traditional one, which designs for a single worst-case scenario and ignores the uncertainty. And probabilistic earthquake hazard assessment, P E H A, the modern one, which considers a whole range of possible scenarios and accounts for most of the uncertainties. Let's start with the simpler one.

A typical D E H A has four steps: source, seismicity, path, and site. Think of it as following an earthquake's journey: where it starts, how big it is, how it travels, and what it does when it arrives under our bridge.

Step one: identify every fault that could produce significant shaking at the site. Each fault is described by its location, length, focal depth, and three angles: the strike angle, which is the direction of the fault line on the ground measured from north; the dip angle, how steeply the fault plane goes down; and the slip, or rake, angle, the direction in which one side slides against the other. The block above an inclined fault is the hanging wall, and the block below is the foot wall.

Faults also differ in mechanism. In a normal fault, the hanging wall slides down, as the crust is pulled apart. In a reverse, or thrust, fault, it is pushed up, as the crust is squeezed, which is what happens along the Himalaya. In a strike-slip fault, the blocks slide sideways past each other. And oblique-slip is a mix. Watch the normal case.

The geometry of each fault is idealised as a point, a line, an area, or a volume. Here, three linear sources near our site.

Step two, seismicity. Prepare a catalogue of past earthquakes in the region: their magnitude, epicentre and focal depth. Each circle is a past epicentre, sized by magnitude. Remove duplicate records, make the magnitudes consistent, and you have the final catalogue. Then, D E H A assigns each source the largest magnitude ever observed on it, M obs max. That is the worst case. In the thesis example: eight point two, six point five and six point seven.

Step three, the path. For each source, find the shortest source-to-site distance R, and the physical properties of the rock the waves travel through, written as the set P. Here: ten kilometres, seven and a half, and eight. Figure two point seventeen.

Okay, pause the earthquake for a second! Step three needs one big idea we haven't built yet: the response spectrum. It's everywhere in this thesis, so let's build it from scratch. Trust me, it's a lovely idea, and it takes about two minutes.

Take a row of simple oscillators: each one a mass on a stick, a single degree of freedom system, with five percent damping. Short sticks are stiff, with short natural periods; tall ones are flexible, with long periods. Now shake them all with the same ground motion.

For each oscillator, record just one number: its peak absolute acceleration during the whole shaking. Plot that number against the oscillator's natural period. That point is the spectral acceleration, S A of T.

Do it for every period, not just four, and join the points. That curve is the response spectrum of this ground motion. It answers one beautiful question: if a structure with period T, and five percent damping, stood here during this earthquake, how hard would it be shaken? A bridge pier is, to a good first approximation, exactly such an oscillator, so we can read its demand straight off the curve.

Now step three makes sense. An attenuation relation, also called a ground motion prediction equation, or ground motion model, predicts the spectral acceleration at the bedrock, at each period T i, from three things: the magnitude, the source-to-site distance, and the properties of the path. Equation two point one. These relations are fitted to many recorded ground motions, and you must pick one developed for regions with similar geology to yours.

Feed each scenario into the attenuation relation and you get three spectra at the bedrock. Look at how they cross! The closer, smaller events, sources two and three, give higher spectral accelerations at short periods. The distant but much larger event, source one, dominates at long periods.

Why does the big, distant earthquake win at long periods?

Here's the physics. A large earthquake ruptures a long fault over many seconds, so it radiates a lot of long-period energy. Short-period, high-frequency waves are absorbed quickly as they travel through rock, while long-period waves travel far with little loss. So a nearby small event shakes stiff, short-period structures hardest, and a distant great event shakes flexible, long-period structures hardest. Tall bridges and tall buildings far from a big fault know this very well.

Step four, the site. The soil deposit above the bedrock can amplify or de-amplify the shaking, so each spectrum is modified for the local soil. Finally, D E H A picks the scenario that produces the largest ground motion at the site. But notice the problem already: no single scenario is largest at all periods. One option is the envelope of all three, this thick line. We'll come back to this in section two point four point three, and it's going to cause trouble!

Quick recap! D E H A has four steps: source, seismicity, path and site. Each fault gets its biggest observed magnitude. A response spectrum shows how hard an oscillator of each period gets shaken. And an attenuation relation turns magnitude and distance into spectral acceleration. Got it? Brilliant. Now let's make it probabilistic!


## C2S08_PEHA  (starts at 00:54:12)

Here's a puzzle. Small earthquakes happen all the time. Huge ones are rare. So which one should scare a bridge designer more? The answer is: both, in exactly the right proportions. Let's see how. Section two point four point two: probabilistic earthquake hazard assessment, P E H A, from the classic work of Cornell in nineteen sixty-eight. It follows the same four steps, source, seismicity, path and site, but now it embraces the uncertainty in the size and location of earthquakes, how often they recur, and how much the shaking varies for a given magnitude and distance. Let's see each step change.

In step two, instead of the largest observed magnitude, P E H A assigns each source a possible maximum magnitude, M pos max, based on the physical potential of the fault, its size and slip, which need not have been seen in the past. And it adds a recurrence model, f M of m, saying how often each magnitude occurs. As background, the classic one is the Gutenberg Richter law: the logarithm of the yearly number of earthquakes of magnitude M or more falls in a straight line, log N equals a minus b M. With b near one, every extra unit of magnitude is about ten times rarer. Truncated at M pos max, it bends down to zero there.

In step three, an earthquake could rupture anywhere along the fault, not just at its closest point. So the distance R becomes a random variable with a probability distribution, f R of r. Each ray is one possible rupture location; collect their distances and you get this histogram.

Which attenuation relation should we trust? Experts disagree, and that disagreement is itself an uncertainty, called epistemic uncertainty, meaning uncertainty from limited knowledge. P E H A handles it with a logic tree. Several relations are used, each with a weight that reflects our confidence in it, and the weights add up to one.

Equation two point two gives the weighted mean spectral acceleration at period T i, over all N c earthquakes in the catalogue, and equation two point three the weighted standard deviation. Now we don't have one number for the shaking, we have a whole distribution.

Equation two point four. For a given earthquake scenario, magnitude m at distance r, the logarithm of the spectral acceleration is treated as normally distributed, with the mean and standard deviation we just found. So the chance of exceeding a particular value im is the red tail: one minus capital Phi of, ln im minus the mean, over the standard deviation. Even a modest earthquake has some chance of shaking us hard!

Now the grand combination, equation two point five, the hazard function. In plain words: for every possible magnitude and every possible distance, take the chance of exceeding im in that scenario, multiply by how likely that scenario is, and add it all up. That is the total theorem of probability at work. The result is the probability of exceeding im in a given year, at the site location L.

Why add up over all scenarios instead of picking the worst one?

Because the danger at a site comes from many places at once. Small earthquakes are frequent and big ones are rare. A frequent moderate earthquake nearby, with a small chance of strong shaking, can contribute as much as a rare great earthquake far away. Picking only the worst one ignores all of that. Weighing every scenario by how likely it is gives the honest yearly chance of strong shaking.

Plot that probability against im and you get the hazard curve, on a log scale. It falls steeply: strong shaking is much rarer than mild shaking. Each point answers: how likely is it, in a year, that the spectral acceleration at this period exceeds this value?

Here's the key idea of the whole section. Repeat the hazard curve for many natural periods. Four are shown here.

Now draw a horizontal line at one fixed probability, p one, on every hazard curve, and read off the spectral acceleration where each curve crosses it. Then plot those values against their periods.

Join them, and you get a response spectrum in which every single ordinate has the same probability of being exceeded. That is a uniform hazard spectrum, and same probability of exceedance is exactly what uniform hazard means. Choose a smaller probability p two, and you get a higher spectrum for rarer shaking. This is how modern design spectra are made, and what all six Standards are based on. Step four, the site, then modifies it for the local soil, just as in D E H A.

Here's one to think about. A uniform hazard spectrum. Uniform in what sense, exactly?

Every point on it has the same probability of being exceeded, the same return period. Notice what it does not say. It makes no promise that every structure designed with it ends up with the same risk. Keep that gap in mind.

Recap time! P E H A keeps the four steps but makes everything a distribution: magnitude, distance, and the shaking itself, with a logic tree for expert disagreement. Equation two point five adds it all up into a hazard curve, and slicing many hazard curves at one probability gives the uniform hazard spectrum. Hold on to that word, uniform. It's going to come back with a twist!


## C2S09_DEHAvsPEHA  (starts at 01:00:13)

Section two point four point three. Here's a tempting shortcut! Why not skip all that probability, find the worst possible earthquake, and design for it? Sounds safe, right? Well, the thesis finds two big problems with it, and by the end of this section you'll see why the worst case doesn't even exist.

Back to our three faults: magnitudes eight point two, six point five and six point seven, at ten, seven and a half, and eight kilometres. The natural choice, the largest magnitude on the nearest fault, already doesn't work: the worst event at short periods is not the worst at long periods. There is no single worst-case event for all periods. Taking the envelope is one option, but then the design spectrum doesn't belong to any real earthquake.

Even with a scenario chosen, the spectra from attenuation relations are medians of recorded motions. Recorded shaking scatters a lot around that median. By definition, about fifty percent of real motions exceed the median! So a median spectrum is hardly a worst case.

So D E H A often uses the mean plus one standard deviation. Better, but even that is exceeded in about sixteen percent of cases. And mean plus two sigma? Still exceeded two and a bit percent of the time. Wherever we stop, larger events and stronger shaking remain plausible. A true worst case simply doesn't exist.

So, in practice, designers pick a reasonably large event, typically a nearby high-magnitude earthquake. It used to be called the maximum credible earthquake, M C E. Today, keeping the same acronym, it's called the maximum considered earthquake: a quiet admission that even larger events are still credible. I love that the name itself changed to be more honest!

A common surprise when switching from D E H A to P E H A is that the hazard goes up. Three reasons: P E H A includes the variability of the shaking, the standard deviation, which D E H A ignores; it includes epistemic uncertainty through the logic tree; and the possible maximum magnitude is usually larger than the largest observed one, because future earthquakes can be bigger than past ones. Recent studies even suggest treating M pos max as a range.

Yes, P E H A is complex, relies heavily on statistical models, and is sensitive to assumptions. But there is a global shift towards it, because it captures the full range of uncertainty, supports informed decisions, and frees us from subjective, pseudo worst-case scenarios. Keep this in mind for India, which is exactly where we're going next.


## C2S10_IndianHazard  (starts at 01:03:07)

Section two point four point four: the earthquake hazard of India. Here's a surprising fact to start with: India's zone map has been redrawn again and again, and almost every time, an earthquake forced it. Let's see how that happened. It's a real story of learning from earthquakes. Hazard studies produce nationwide hazard maps, so that structural design is harmonised across the country. Classically these are earthquake zone maps, showing the relative severity of shaking. The earliest maps came from historical earthquakes: locating epicentres and drawing isoseismal contours, which are lines of equal perceived shaking intensity.

In nineteen sixty-two, the Indian Standards Institution, now the Bureau of Indian Standards, published the first earthquake design Standard, I S eighteen ninety-three. Its zone map, based on past epicentres and isoseismals, had seven zones, nought to six, for Modified Mercalli intensities from below five up to ten. Zone nought was called non-seismic, with no expected damage.

The nineteen sixty-six revision kept the same approach, with slightly modified boundaries.

Then, in nineteen sixty-seven, a magnitude six point five earthquake struck Koyna, in Maharashtra, a region classified as zone one, low intensity!

So the nineteen seventy edition re-evaluated everything. Seven zones became five, by merging zones nought and one, and five and six. The scale changed to M S K, the Medvedev Sponheuer Karnik scale. Abolishing zone nought ended the idea that any region has no earthquake risk. Koyna moved to zone three, and parts of the Himalayan front and the Kachchh region became zone five.

In nineteen ninety-three, the magnitude six point two Latur earthquake struck a region in zone one, where the expected intensity was five or lower. It experienced shaking up to intensity nine, and seven thousand, nine hundred and twenty-eight people died.

That led to the two thousand and two edition: four zones, two to five, by merging zones one and two, on a preliminary D E H A basis. About fifty-nine percent of India's land was now classified as liable to M S K intensity seven or higher.

And most recently, the new P E H A based drafts, with five zones, two to six.

What's the pattern in this history?

Every revision came after an earthquake proved the map wrong. Koyna and Latur both struck regions believed to be quiet. A map built only from past observations cannot see what hasn't happened yet, and that is precisely the weakness that P E H A, with its possible maximum magnitudes and its full accounting of uncertainty, is designed to fix.

Table two point eight summarises how the zones and intensity levels changed with each edition. Read it column by column, and you can watch the zones merge, from seven, to five, to four.

The latest hazard map comes from a full P E H A, done on a grid of point one degree by point one degree across the whole country, with D E H A used to ensure a minimum hazard where the probabilistic values are low. Over sixty-nine thousand five hundred earthquakes were homogenised and declustered into thirty-three source regions. Different attenuation relations were used for the Himalaya, peninsular India and the subduction zones, with a logic tree for uncertainty, and site effects included. The result: peak ground acceleration, P G A, for a return period of two thousand four hundred and seventy-five years, smoothed into five zones.

Here are the numbers. The widely circulated twenty twenty-three draft gave P G A values of nought point one five, point three, point four five, point six and point seven five g, for zones two to six. The latest twenty twenty-five draft revised them to nought point one five, point two five, point three five, point five and point seven five g. Compare with the current values, from the two thousand and two and two thousand sixteen editions: point one, point one six, point two four and point three six g. The current values are substantially low in the moderate to high zones, largely for the reasons we just saw in section two point four point three.

For each grid cell, the hazard function, equation two point six, gives the probability that P G A exceeds im in T D years: one minus the exponential of minus lambda times T D. Lambda im is the mean annual rate of exceedance, the reciprocal of the return period, and equation two point six point one builds it, just like equation two point five, summing the contribution of every grid cell weighted by its smoothed earthquake activity rate n i.

Where does 1 - exp(-λ T_D) come from?

It comes from treating exceedances as random, independent events in time, which is called a Poisson process. For a Poisson process with rate lambda, the chance of no event in T D years is e to the minus lambda T D, so the chance of at least one is one minus that. Let's check a famous number: a return period of twenty four seventy-five years, over fifty years, gives one minus e to the minus nought point nought two, which is two percent. So the twenty four seventy-five year earthquake is the one with a two percent chance of being exceeded in fifty years. You'll hear that phrase everywhere!

Finally, for each zone, a simple scaling rule was fitted to the site results, equation two point seven: the intensity for any return period T R equals the twenty four seventy-five year intensity times T R over twenty four seventy-five, to the power k i, a zone-specific factor. Turn it around, put it into equation two point six, and you get equation two point eight: a simple, zone-specific hazard function. k i is nought point four two for zones two and three, and nought point two six for zones four, five and six. The thesis calls this the Standard-based hazard function, and it will power all the risk calculations later in the thesis. So let's get a real feel for it.

Here are the two curves, for a fifty-year design life, plotted against im divided by the twenty four seventy-five year value. At a ratio of one, both curves pass through two percent in fifty years, of course: that's how im twenty four seventy-five is defined.

But look at half the twenty four seventy-five year intensity. In zones two and three, half of it has a return period of four hundred and seventy-five years: ten percent in fifty years. In the high zones, half of it comes back every hundred and seventy-two years: twenty-five percent in fifty years! The high-zone curve is flatter in im. Its rare earthquakes are not much stronger than its common ones, so moderate shaking is far more frequent relative to the design level.

Why does this matter for the rest of the thesis?

Because two zones designed for the same point on the hazard curve experience very different amounts of moderate shaking over their lives. Risk adds up the whole hazard curve, not just one point on it. So the same uniform hazard design leads to different risk in different zones. That's exactly the problem we met in Chapter One, and the reason this thesis designs for uniform risk instead. Isn't it neat how it all connects?

Last recap for hazard! India's map grew up one earthquake at a time, and the new drafts finally use a full P E H A. Equation two point eight packs each zone's hazard into one neat formula, and k sets how steep it is. Next up: how do we actually check whether a pier survives all this shaking? See you there!


## C2S11_PerformanceAndModels  (starts at 01:11:27)

Okay, here's a puzzle for you! You've designed a bridge pier. It looks great on paper. But you can't build the real bridge and shake it to pieces just to check. So how do engineers find out how it will behave in a big earthquake? We build a virtual bridge, inside a computer, and we shake that instead! In this part we build that virtual bridge, piece by piece.

There are two broad approaches. The first, the traditional one, works out two things separately. The capacity of the bridge: how much it can take. And the demand from the earthquake: how much it will be asked to take. Then it compares them.

Capacity usually comes from nonlinear static analysis, pushing the bridge sideways, monotonically or back and forth. For the demand there are two options. Option a: a Standard response spectrum, modified for nonlinear behaviour. Option b: nonlinear response history analysis, actually shaking the model with real earthquake records. Option a is simple. Option b captures dynamic effects, but it is a lot more work.

The second approach is the contemporary one, used by FEMA P695 and FEMA P58. Skip the separate capacity curve. Shake the model directly, and simply check whether a chosen performance quantity is reached. For example, has the concrete reached its crushing strain? Has the hinge section reached its yield curvature? Clean and direct!

Let me show you option a, because it's beautiful. The earthquake demand is a response spectrum: spectral acceleration against period. Our pushover capacity curve is base shear against displacement. Different axes, different languages! So how can they ever meet?

Here's the trick. Every period T turns spectral acceleration into spectral displacement through SD equals T squared over four pi squared, times SA. Watch the spectrum walk over to the new axes. Now short periods sit near the origin and long periods stretch far to the right.

And the pushover curve is converted too: base shear divided by the effective modal mass gives an acceleration, and roof displacement divided by the participation factor gives a displacement. Same language now!

And where they cross is the performance point: the displacement the bridge is expected to reach in that earthquake. Read off the damage there, and you have your answer.

Three well-known methods make this efficient while keeping it simple: the capacity spectrum method of ATC 40, the target displacement method of Eurocode 8, and the equivalent linearization method of FEMA 440. They differ in how they reduce the elastic spectrum for the extra damping and ductility of a yielding bridge.

Why bother converting both curves?

Because they literally speak different languages. Capacity is force and displacement; the spectrum is acceleration and period. The conversion puts each period on a straight line through the origin, so a demand and a capacity can finally sit on the same graph. Then 'capacity equals demand' is just a crossing point. Neat, right?

But wait. Both approaches need something first: a model of the bridge that behaves realistically when it goes nonlinear. And then, laws that tell each material how to behave. So, which model?

The thesis focuses on relatively slender piers, the common kind in bridges, with enough shear capacity, which capacity design from section two point one guarantees. Such a pier bends; it doesn't fail in shear. So it can be modelled as a one-dimensional frame element, a line with section properties, plus hinge properties where it yields. Or, for more accuracy, as a full finite element model, at a much higher cost.

Models a and b are lumped plastic hinge models. All the plasticity is squeezed into one point at the end of the element: a zero-length segment in a, or a rotational spring in b. Both need a member-level law: moment against rotation.

Models c and d are distributed plastic hinge models. In c, a finite-length nonlinear element sits at the end, and it needs a section-level law: moment against curvature. In d, the hinge region is sliced into fibre cross-sections at regular intervals, and every little fibre gets a material-level law: stress against strain. Then e, a full three-dimensional finite element model, also needs material laws. From a to e, the rigour and the accuracy both go up.

Why not always use the full finite element model?

Because of numbers! Remember, risk needs the bridge shaken by many records at many intensity levels. That's thousands of nonlinear analyses. A full 3D mesh of a pier is slow, and much harder to build and check. A fibre model keeps the material physics at a tiny fraction of the cost. That's the sweet spot, and you'll see the thesis use it.

If plasticity spreads over a length, the next question is obvious: how long is it? Many expressions exist, from Priestley and Park in 1987 to Bae and Bayrak in 2008. Over the years, researchers realised that a hinge grows from three separate mechanisms. Let's meet them one by one.

Mechanism one, the moment gradient. Push the top of a cantilever pier sideways. The bending moment is zero at the top and grows linearly to its biggest value at the base.

Now draw the yield moment. Everywhere the moment exceeds it, the steel has yielded. That red zone is the spread of plasticity! A longer shear span, so a taller pier, and a higher compressive axial load both make that zone longer.

Mechanism two, tension shift. In a deep section, cracks run diagonally, not flat. So the force in the tension steel at one level is set by the moment a bit further down. As the depth d grows, the deformation shifts from mainly flexural towards shear, and the plasticity spreads further up.

Mechanism three, strain penetration. The longitudinal bar doesn't stop straining at the top of the footing. It keeps going inside, passing its force gradually into the surrounding concrete, until it slips. A thicker bar has more force to pass, so it penetrates further. The rotation from that slip looks like extra hinge length.

Put the three together and you get the form of equation two point nine. The hinge length L p equals alpha one times the axial load ratio P over P c times the height H, the moment gradient part. Plus alpha two times d, the tension shift part. Plus alpha three times phi L, the bar diameter, for strain penetration. Plus a constant, alpha four.

Here P is the axial load on top, P c the axial capacity of the gross cross-section, d the largest cross-section dimension, and phi L the diameter of a longitudinal bar. The alphas are statistical coefficients that Ning and Li fitted in 2016 to a large number of past experiments.

Why do bridge piers need distributed hinges?

Because bridge piers are big, much bigger than building columns. In a big pier, plasticity spreads a long way up, gradually. A lumped hinge squeezes all of that into one point and misses it. A distributed hinge follows the spread. And of the two distributed options, the fibre model is the one the thesis picks, which means we now need material laws for every fibre.

Quick recap! Two ways to evaluate: capacity against demand, or shake directly and check. Five ways to model a hinge, from a single point to a full mesh. A hinge grows from three mechanisms. And big bridge piers want fibre hinges. Which raises the next question: how does each fibre behave? Steel first!


## C2S12_SteelLaws  (starts at 01:20:05)

Steel and concrete are like two characters in a film. Very different personalities! Steel is the dependable one: strong in tension, stretchy, forgiving. Concrete is tough in compression but cracks the moment you pull it. And our pier needs both to cooperate. Let's start with steel.

Here's a pier cross-section, chopped into fibres. The outer ring is cover concrete, unconfined. The inside is the core, squeezed by the hoops, so confined. And the dots are the longitudinal bars. Each fibre needs a stress-strain law.

And here's the twist: both materials behave differently in compression and in tension. Steel, because a bar in compression can buckle. Concrete, because in compression it depends on the confinement from the hoops. So we need four laws. Let's go!

Three classic laws are widely used for steel in tension. First, Ramberg and Osgood, 1943. Strain equals the elastic part, sigma over E, plus a plastic part that grows as a power of the stress. That single smooth expression bends gracefully from elastic to plastic.

The exponent n sets how sharp the knee is. Small n, a lazy, rounded yield. Big n, an almost sharp corner. It's simple and fast, so it's ideal for monotonic loading, the kind you use in a pushover. The original model had no cyclic rules; those were added later, in 1967 and 1981.

But an earthquake doesn't pull once. It pulls, pushes, pulls, pushes. And here's something weird about steel. Pull a bar past yield, then reverse the load. It doesn't stay elastic until minus f y. It starts yielding much earlier, with a rounded curve. That's the Bauschinger effect. Why does that happen?

Why does steel yield early after a reversal?

Because yielding leaves a memory inside the metal. Plastic flow moves tiny defects, dislocations, and piles them up against grain boundaries. Those pile-ups leave back-stresses behind. When you reverse the load, the back-stresses push in the same direction as your load, so yielding starts sooner and more gently. A good cyclic law has to capture that rounding.

The Menegotto-Pinto model, 1973, handles this. Between two reversals, the curve runs from the reversal point, epsilon r and sigma r, towards the point where two straight lines meet: the elastic line and the hardening line. In normalised form, sigma star equals b epsilon star, plus one minus b epsilon star over one plus epsilon star to the R, all to the power one over R. b is the hardening ratio, and R controls how round the corner is.

Here's the magic: R shrinks as the plastic excursion xi grows, so each new loop is rounder. That's the Bauschinger effect, built in. The model also has an isotropic hardening rule, and a memory rule that keeps it numerically stable when the loading is messy. Watch a bar go through three growing cycles.

That's why it's so popular for reinforced concrete members under complicated histories with lots of load reversals. Like, say, an earthquake!

The third model, Dodd and Restrepo, 1995, goes further. It lets the unloading stiffness drop as plastic strain builds up, and it links the ultimate tensile strain to how much the bar was compressed before. Perfect for low-cycle fatigue, where a bar fails after a few big cycles. The price? Eight calibration parameters, and more computing.

So, pick the law for the job. Ramberg-Osgood for a quick monotonic pushover. Menegotto-Pinto for realistic cycles. Dodd-Restrepo when fatigue matters. The choice depends on how much detail you need.

Now look closely at all three loops. Notice anything? Here's a hint: compare the top half with the bottom half.

They're perfectly symmetric! Same in tension, same in compression. None of these laws knows that a bar in compression can buckle. And in a real pier, once the cover concrete spalls off, the bar has nothing holding it between the hoops, and it bends out sideways. Spooky, and important.

Push on a bar that's restrained only at the hoops, spaced s apart, and at some point it bows out between them. Buckling! Its stress drops, and on the next pull it has to straighten out first. So in compression the curve looks completely different from tension.

Classically there are two ways to include it. The explicit approach, like Papia and co-workers, or Russo, both 1988, works out the buckling stress or strain separately, from the geometry of the section, and feeds it to the analysis. So you can say exactly when the bar buckled.

The implicit approach builds buckling right into the cyclic curve, which becomes asymmetric. Monti and Nuti, Chang and Mander, Suda, Pantazopoulou, and Dhakal and Maekawa all went this way. It's more realistic, but there's no single number that says 'buckled here'.

Here's the difference on one graph. In blue, a symmetric law. In red, an implicit buckling law: after a little plateau, the compressive stress falls away as the bar bows out.

So which approach should we use?

Why choose? The explicit approach tells you when buckling happens, but its curve ignores it. The implicit approach has a realistic curve, but no clear marker. So the efficient strategy is to use both: get the buckling stress or strain from an explicit model, and use the implicit model as the law in the analysis. Keep this in mind, because buckling becomes one of the damage states later on!

Quick recap! Each fibre needs a law, four in total. For steel in tension: Ramberg-Osgood, Menegotto-Pinto and Dodd-Restrepo, from simple to sophisticated. And in compression, the bar can buckle, so we flag it explicitly and shape the curve implicitly. Next up, concrete, the dramatic one!


## C2S13_ConcreteLaws  (starts at 01:26:50)

Concrete! Amazing in compression, and almost hopeless in tension: it cracks at roughly a tenth of its compressive strength. So surely we can ignore the tension part? Nope! That tiny bit of tension changes how stiff a pier is, and so how it moves in an earthquake. Let's see how.

Two widely accepted models describe concrete in tension: Hordijk, and Reinhardt, from the 1980s. Tension doesn't care about confinement, so the same law serves cover and core. Because there are so few models, the thesis adds two simple extremes to compare with: a brittle one and a linear one.

All four rise in a straight line to the tensile strength, with the same slope as in compression. After the peak, they part ways. Brittle: a sudden drop to zero. Linear: a straight line down to an ultimate tensile strain. Hordijk and Reinhardt: smooth, curved descents in between.

Does the choice matter? The thesis tests it on a real-sized pier section, two metres by two metres. I've rebuilt that check here with a fibre section: about one percent steel, a modest axial load, and each of the four tension laws.

Watch the moment just after cracking. Brittle: a sudden drop, as all the concrete tension vanishes at once. Linear: the most gradual. Hordijk and Reinhardt fall in between the two extremes.

Concrete really does crack suddenly. So why not the brittle law?

Great question. A crack is sudden, at the micro level, for a tiny piece of concrete. But a fibre in a pier section is big. It holds several cracks and the concrete in between. And between the cracks, the bond with the steel still lets the concrete carry some tension. That's called tension stiffening. So a big fibre needs a spatially averaged law, mean stress against mean strain.

That's the idea of control volume, from Maekawa and co-workers: micro, meso and macro levels. Our fibres are macro. The brittle law would only work with tiny fibres, far too expensive for a pier. The linear law misses tension stiffening after cracking, so it's unrealistic. Hordijk and Reinhardt both capture it. And against tests by Carreira and Chu, and by Espion and Halleux, on five columns with one-third of a percent up to 1.68 percent steel, Reinhardt does slightly better. Winner: Reinhardt!

Now the big one, compression. The Hognestad model, 1951, was the first widely accepted law. A parabola up to the peak strength at strain epsilon zero, then a straight line down to 85 percent of the peak at an ultimate strain of 0.0038. Simple, and great for design.

Kent and Park, 1971, keep the same rising parabola, but give an empirical expression for the strain at 50 percent of the peak on the way down. It's calibrated up to M60.

And Carreira and Chu, 1985, based on Popovics, use one single expression for the whole curve, with a shape factor beta. Validated from M10 to M70! It has no ultimate strain of its own, so the thesis borrows the Kent-Park value to end it.

Here are five grades with Carreira-Chu. Look at the peaks: as the grade goes up, the strain at the peak moves to the right. Stronger unconfined concrete peaks a little later. Remember that, because a plot twist is coming.

Quick history. Back in 1906, Considère noticed that concrete columns wrapped in transverse steel are stronger. Richart and colleagues measured it in 1928 and 1929. By the mid-twentieth century, people saw that good hoops also give much more rotation capacity, and that shaped earthquake design. So everyone wanted a law for confined concrete.

Here's the mechanism. Squeeze concrete along the pier, and it wants to bulge sideways. That's the Poisson effect, and near crushing it grows dramatically. The hoops resist the bulge, so they push back with a lateral pressure. And concrete squeezed from the sides can carry much more stress, and strain much further before it crushes!

One catch: between the ties, the pressure arches inwards, so the concrete near the middle of each side is less confined. That's why the tying arrangement matters so much.

Researchers found six factors that control confinement: a, the concrete strength. b, the amount and layout of longitudinal steel. c, the amount, spacing and tying of the hoops. d, the size and shape of the confined core. e, the strain rate and strain gradient. And f, the axial load.

Among many models, five are well validated. Park, Priestley and Gill: Kent-Park with a confinement factor, square columns only. Sheikh and Uzumeri: parabola, flat plateau, then a straight drop, and it considers axial load. Mander, Priestley and Park: built on Popovics, with a mechanics-based confining pressure, valid for circular, square and rectangular sections, cyclic loading and different strain rates. Kappos: adjusts for the tying arrangement. And Saatcioglu and Razvi: mechanics-based too, but with no ultimate strain.

The catch with all of them? Each was fitted to its own experiments, limited in geometry, material, loading and supports. With no closed-form expression purely from mechanics, no single model is universal. Still, one is used far more than the others, because it was checked against so many tests: Mander, Priestley and Park.

Here's how Mander works, in four steps. First, the lateral confining pressure: half of an effectiveness factor k e, which accounts for that arching, times the hoop steel ratio rho s, times the hoop yield strength.

Second, the confined strength, from a failure surface fitted to triaxial tests. Third, the strain at the confined peak: five times the strength gain, added on. Fourth, the Popovics curve through that peak. The standard forms are on screen.

And here's what it produces. On the left, grades from M20 to M50 with the same hoops. On the right, M40 with hoop spacing from 75 to 225 millimetres. The dashed curve is unconfined M40 for comparison. I've used a 500 millimetre core and 12 millimetre hoops, just to show the trends.

Closer hoops: higher strength and far more strain capacity. That's why seismic codes are so fussy about hoop spacing! Now, the plot twist I promised. Look at the peaks on the left. As the grade goes up, the strain at the confined peak goes down. But for unconfined concrete, it went up! What?

Why does a stronger grade peak earlier when confined?

Here's the reason. The same hoops give the same confining pressure, whatever the grade. But for a stronger concrete, that pressure is a smaller fraction of its strength. So the relative strength gain is smaller. And in Mander's law, the peak strain grows with that relative gain. Smaller gain, earlier peak. Stronger concrete simply gets less help from the same hoops!

One last honest point. Mander ties the ultimate compressive strain to the fracture of the hoops, through an energy balance. The thesis notes that this gives unrealistically high ultimate strains. So the ultimate strain needs care, and that matters later, when crushing of the core becomes a damage state.

Check your understanding. Same hoops, stronger concrete. Does the strain at the confined peak go up or down? And why?

It goes down. The same hoops give stronger concrete a smaller relative boost, so the confined peak arrives earlier. That's the plot twist from a minute ago.

Quick recap! In tension, the averaged Reinhardt law wins. In compression, three classic unconfined laws. Hoops squeeze the core, so it gets stronger and much more ductile. Mander is the workhorse, with one caution on ultimate strain. So our virtual pier is built! Next: how do we shake it?


## C2S14_StaticDynamicAnalysis  (starts at 01:35:52)

Our virtual pier is built. Every fibre knows how to behave. So now the fun part: how do we load it? There are two ways. Push it slowly sideways, or shake it with a real earthquake. Which one tells the truth? Let's find out!

Nonlinear static analysis, classically called pushover analysis. You push the model sideways in small displacement steps, so slowly that there are basically no accelerations. At every step you record the base shear. Plot it against the displacement, and you get the capacity curve.

It was developed in the 1990s as an extension of the equivalent static force method, using the same lateral force pattern. But here's the key: it is not meant to give design forces or stresses. Its job is to show the overall nonlinear behaviour. How far can the bridge deform? Which members get damaged, and in what order? Are there sudden jumps in strength or stiffness that would concentrate damage in one place?

Push it back and forth, a cyclic pushover, and you learn even more. The loops get softer: stiffness degradation. Their peaks drop: strength deterioration. They get pinched near the middle, as cracks open and close. And the area inside each loop is the energy the pier dissipates.

So what's the catch? Pushover relies on a single mode shape and a load pattern that never changes. But as a structure yields, its behaviour changes, and higher modes can join in.

If higher modes matter, a fixed pattern overestimates the response in some places and underestimates it in others. That's why researchers built smarter versions: adaptive pushover, by Bracci and co-workers, and Gupta and Kunnath. Modal pushover, by Chopra and Goel. And coupled nonlinear static analysis, by Camara and Astiz.

So, is pushover useless for bridges? Have a guess before I answer!

Not at all! It works well whenever the fundamental mode dominates. And that happens when the piers have symmetric stiffness, or when the deck is relatively stiffer than the piers. With elastomeric bearings, or modern pot and spherical bearings, the deck usually is stiffer than the bearing and pier system. So pushover suits a wide range of bridges. Good news!

Now the realistic one: nonlinear response history analysis. We solve the equation of motion, step by step in time. Mass times acceleration, plus damping times velocity, plus the restoring force, equals minus mass times the ground acceleration.

The restoring force is the nonlinear part. The stiffness matrix is updated at every time step, to follow both material and geometric nonlinearity. And so, in one go, it captures everything pushover misses: forces from acceleration and velocity, degradation and deterioration, forces moving from one member to another, and higher modes. The price: you need real earthquake records as input.

Here's a single yielding pier, with a period of 0.8 seconds, riding a synthetic earthquake. On top, the ground acceleration. Below, the top displacement. On the right, its force against displacement. Watch the loops appear the moment it yields.

And there it is. Every loop is energy dissipated by yielding. The pier ends with a permanent offset, a residual displacement. A pushover could never show you that sequence.

Why do we need many ground motions, not just one?

Because every earthquake is unique. Same intensity, different frequency content, different duration, different order of pulses, and so a very different response. That spread is called record-to-record variability. So we need several records. And since each has its own intensity, we scale them all to a common target intensity. Which brings two big questions: which records, and how to scale them?

Selection starts from one principle: the records must be compatible with the hazard at the site. Far from the fault, the key is that their spectral shape matches the target spectrum over the relevant period range, as Haselton and co-workers stressed. Then come magnitude, distance, fault mechanism and local soil.

Near a fault, there's a second must: velocity pulses. When the rupture travels towards the site, the waves pile up into one big, long pulse. That's directivity. And the permanent ground offset gives a fling-step. One pulse like this can hit a bridge like a battering ram.

And how many records? Common practice is three, in the AASHTO specifications and the Japanese road bridge code. Seven, in Eurocode 8 and Caltrans. Or eleven, in the Canadian code. But the right number is still an open research question.

It depends on what you want: which response, means or the full distribution, how accurate, maximum or collapse, and how inelastic the bridge gets. So, as Luco and Cornell said, check that your number is sufficient before you use it.

An earthquake's intensity depends on three features: amplitude, frequency content, and duration of strong shaking. Scale all three, and you've destroyed the real record. So you scale one feature at a time, and estimate the variability from the other two. Most strategies scale amplitude.

The intensity measure, I M, is the yardstick you scale to. Scalar ones: peak ground acceleration, P G A. Spectral acceleration at the fundamental period, S A of T one. The spectrum over a period range, T L to T U. Or spectrum intensity, the area under the spectrum, which goes back to Housner in 1952 and Arias in 1969.

Let's try it. The red curve is the target spectrum. Here are five records, as they were recorded. Look at the spread! Our pier has a fundamental period of one second.

Option one: scale each record so its spectral acceleration at T one hits the target exactly. Watch: they all pass through one point! The spread there drops to zero. Studies by Shome and others showed this gives lower dispersion in the response than P G A scaling.

But look away from T one. At longer periods, the records still disagree a lot. And a yielding pier doesn't stay at T one!

Why scale over a period range instead?

Because a pier cracks and yields as it shakes, and that softens it. Softer means a longer period: period elongation. So the spectrum at longer periods matters too. Scaling over a range, S A from T L to T U, minimises the error between the record and the target over that whole range.

So, option two: pick one factor per record that fits the target best over the whole band, here from half a second to two seconds. Nothing passes exactly through one point, but every record now hugs the target across the band.

When should you use which? S A of T one is structure-specific: perfect to check a design against its own design-level intensity. P G A is structure-independent. More scatter, yes, but it's the same yardstick for every bridge, so you can compare different bridges at the same location.

Real earthquakes shake in three directions at once. Vector-valued intensity measures, with several parameters, reduce the scatter further, and reveal how spectral shape drives the response. For bi-directional analysis, the usual strategy combines the two horizontal components into one spectrum, and scales that to the target.

And the vertical component? Recent earthquakes showed it can be severe, at least near faults, so tri-directional analysis matters. But for tri-directional analysis there's only one scaling strategy available: take the scale factor from the bi-directional method, and apply the same factor to the vertical component too.

Why one factor for every component?

Because the ratio between the components is part of the earthquake's character. Scale X by two and Z by three, and you've invented a ground motion nature never made. One factor for all keeps the record natural. But notice: just one strategy for tri-directional scaling, borrowed from two directions. Hmm. Sounds like room for improvement, doesn't it?

Two more tools exist. Spectral matching tweaks a record's frequency content until its spectrum follows the target closely. And duration-based scaling, by Bradley, combines spectrum intensity with Arias intensity, a measure of earthquake energy, within the strong-motion duration.

Quick recap! Pushover shows capacity and damage order, and works well for most bridges. Response history is the realistic one, with many records, chosen by spectral shape and scaled with care, one factor for all three components. So we can shake our bridge. But what question are we actually asking? That's next!


## C2S15_EvaluationTypes  (starts at 01:45:48)

Imagine you own a bridge. You could ask three very different questions. One: how does it behave if the design-level shaking hits? Two: what happens if that famous 1971 San Fernando earthquake happens again? Three: how often will my bridge be damaged over the next 50 years? Each question has its own kind of evaluation. Let's see them.

Intensity-based evaluation checks the bridge under one defined level of shaking, whatever its likelihood and whatever its source. That level comes from a target response spectrum, usually the five percent damped elastic one. Think: design-level earthquake, or maximum considered earthquake.

Using a fragility curve, the probability of reaching a damage state at each intensity, you read off one number. In this made-up example, with a median of 0.8 g and a dispersion of 0.5, at the design intensity of 0.4 g there's about a 8 percent chance of that damage state.

That's great for checking code compliance, and for early design checks. But notice what's missing. It never asks how likely that shaking is. The answer is conditional on the intensity. So it can't tell you the damage or loss to expect over the bridge's design life. Not a tool for long-term risk.

Scenario-based evaluation looks at one specific earthquake event: a magnitude and a source-to-site distance. First, a quick hazard step works out how hard that event would likely shake the site, like step three of the hazard assessments we saw earlier.

If you want the consequences of the plausible worst case, you run step three of D E H A for that worst-case scenario, and get one target spectrum. If you want all the possible shaking levels from that event, from the uncertainty in the attenuation relations, you run step three of P E H A, and get many target spectra. That spread, shown here in amber, is the big difference from intensity-based evaluation.

Multiply the fragility by the spread of shaking and add it all up, and you get the chance of damage for that event. With lognormal curves, it even has a neat closed form. Here, for a median shaking of 0.5 g with a spread of 0.6, about 27 percent.

It answers the owner's what-if questions beautifully, especially for a bridge near a major active fault. What happens to my bridge in San Fernando if the 1971 earthquake happens again? But it ignores every other earthquake in the region, and how likely each one is. Its result is conditional on that one event.

Time-based evaluation is the big one. It considers all the earthquakes that might happen at the site over a defined period, one year, fifty, a hundred. It joins two ingredients: the hazard curve from a rigorous P E H A, on the left, telling how often each intensity is exceeded...

...and the fragility of the bridge from response history analyses, on the right. Combine them, and you get how often a damage, loss or disruption threshold is exceeded per year.

Here's the integral, the heart of performance-based earthquake engineering. The annual rate of reaching a damage state equals the fragility at each intensity, times how often that intensity occurs, which is the slope of the hazard curve, summed over all intensities.

With a power-law hazard curve and a lognormal fragility, there's even a lovely closed form. Plug in our example: a hazard of one in 475 years at 0.4 g with slope 2.5, and the same fragility. The damage state is reached about once in 1230 years. Over a 50-year life, that's a 4.0 percent chance. Now that's a number an owner can plan with!

Why bother with all this extra work?

Because it's the only one of the three that covers everything: all the sources, magnitudes, distances, wave paths and site conditions, each weighted by how likely it is. Its answer is real risk, a rate or a probability over time. That's what owners need for long-term decisions about investment, insurance or retrofit, balancing acceptable losses against the cost of reducing them. Yes, it's data-hungry and compute-hungry. But it turns complex behaviour into numbers you can act on.

Here they are side by side. And here's why this matters for the thesis. Its whole goal is uniform risk: piers whose chance of damage over their life is the same, wherever they're built. That's a time-based question. So time-based evaluation is the engine under everything that's coming.

Pause and pick. Which type of evaluation gives the absolute risk that uniform risk-based design needs?

Option c, time-based. It's the only one that considers every possible event, weighted by how often it happens, so it gives real risk over time.

Quick recap! Intensity-based asks about one shaking level. Scenario-based asks about one event. Time-based asks about all events over time, and gives real risk, which is exactly what uniform risk needs. But one thing is still missing. Damage itself. How do we even measure it? That's next!


## C2S16_DamageEvaluation  (starts at 01:51:37)

Picture this. The shaking has just stopped. An inspector walks up to a pier, looks at it, and has to answer one question. How damaged is it? And can traffic go back on the bridge tonight?

This thesis uses damage as its definition of performance. So how we describe damage, and how we put a number on it, is not a side detail. It's the heart of everything that follows. Let's see what the literature offers, and where it falls short.

Damage in a reinforced concrete pier shows up as six things you could actually see, or measure. Engineers call them phenomenological damage states. Three happen to the concrete, and three to the longitudinal bars.

First, cracking. Concrete is weak in tension, so the tension face cracks early. Hairline cracks. Annoying, but not dangerous on their own.

Then the bars on the tension side yield. They stretch past their elastic limit, and the pier starts to keep some permanent deformation.

On the compression side, the cover concrete, the outer skin with no hoops around it, spalls. It flakes off. This is the first damage that really looks scary to the public.

Push further, and the confined core itself crushes. Now the pier is losing its ability to carry the deck.

With the cover gone, the compression bars have nothing to hold them in. Between the hoops, they bow outwards. That's buckling.

And finally a bar fractures. Often a bar that buckled, and then got pulled straight again in the next cycle. At this point, collapse is near.

Notice something, though. I told you a neat order: crack, yield, spall, crush, buckle, fracture. Hold on to that thought. Whether that order is always true turns out to be the whole story of this section.

Design codes that use performance-based design describe performance through damage, plus what the bridge must still do after the earthquake. CALTRANS in the U S and C S A in Canada grade damage as minimal, moderate or major, and link each grade to some of these damage states. New Zealand's N Z T A uses minor, moderate and extensive, but doesn't say how you'd recognise them.

So the codes speak in the language of damage states. Keep that in mind, because the tools we're about to meet mostly speak in numbers.

From the nineteen eighties onwards, researchers tried to boil damage down to a single number: a damage index, D I. Figure two point thirty six sorts them. They are based either on static characteristics, like displacement and stiffness, or on dynamic ones, like period and damping.

The static ones split again. Non-cumulative indices only look at the worst moment. Cumulative ones also count how many times the pier was pushed back and forth. And why would that matter? Because a pier that swings to its peak once is in better shape than one that swings there ten times. Each cycle grinds a bit more.

To make these concrete, let's take the nonlinear oscillator from the last part. Period zero point eight seconds, yield force twenty two percent of its weight, hit by one of our records. Here's its force-displacement history. Every one of these loops is energy turned into damage and heat.

The first and simplest: the displacement ductility damage index. Ductility demand over ductility capacity. Our oscillator reached a ductility of 3.6, and say its capacity is eight. So the index is 0.45. Zero means no damage, one means collapse. Simple, and conceptually solid. But it only sees the single worst moment, and says nothing about which damage states happened.

Next, the flexural stiffness index. Originally the ratio of initial stiffness to secant stiffness, which runs from one to infinity, awkward. So it was flipped to one minus secant over initial, which runs from zero to one. It feels the stiffness loss, but once the peak is reached, it freezes, even though the pier keeps swinging and getting more damaged.

That's why cumulative indices were born. The plastic rotation index adds up the plastic rotation of every half cycle, and divides by the yield rotation. For our run, about 9. Notice the problem? That's not between zero and one at all.

The hysteretic energy index adds up the energy in all the loops, and divides by the elastic strain energy at yield. Our pier: about 17. Again, it runs from one to infinity, so one member might collapse at ten, another at fifty. Different numbers for the same event: collapse.

The combined index, the famous Park and Ang index, fixes that. It adds the ductility term to a scaled energy term, with a factor beta, here 0.1, that normalises the energy against the plastic energy capacity. Result: 0.55, back between zero and one, and still counting cycles.

And the two dynamic ones. The natural period index watches the period lengthen as the pier softens. Since stiffness is the only thing that changes the period, it behaves much like the stiffness index. The damping index compares current damping with initial damping, but measuring damping reliably in every cycle is very hard.

A small note: the thesis describes these indices in words. The formulas here are the usual forms from the original papers it cites.

Why does the range zero to one matter so much?

Because design needs one fixed meaning. If collapse is one point zero for every pier, you can set limits and compare bridges. If one pier collapses at ten and another at fifty, the number means nothing on its own.

Park-Ang is the favourite. So what's wrong with it?

It's the most used index because it was verified against lots of experiments. But it was developed for loading in one direction. Later studies extended it to two. Nobody has done it for three directions. And that beta factor is empirical, fitted to limited tests. So for tri-directional shaking, which is exactly what this thesis does, it's on thin ice.

For single-column piers, where the damage concentrates in the pier, it's far more useful to know which damage states happened, and how severe, than to have one overall number. So modern methods read strains. There are two families.

Three dimensional finite element methods define damage as the free energy of the damaged material over the elastic free energy. They can catch any damage mode, anywhere. Beautiful, but way too expensive for a designer's Tuesday afternoon.

Fibre element methods are the practical ones. A frame model, with fibre hinges at the spots where damage will happen, and you read the strains in the fibres.

But most of them take a shortcut. Instead of watching the cover, the core and the bars all at once, they calibrate from experiments. When was spalling seen? What was the cover strain then? Then they monitor just one or two locations, and infer the rest. And that hides an assumption.

Here's why that assumption is dangerous. This is the pier's cross-section, bending. The strain is a straight line: compression on top, where the cover concrete is, tension at the bottom, where the bars are. The dashed line is the neutral axis, where the strain is zero.

Because the strain is linear, the ratio of bar strain to cover strain is just d minus c, over c. With little axial load, the neutral axis sits high. The bars are far from it, so they're strained a lot. They yield before the cover spalls.

Now add axial load. Say the vertical component of the earthquake presses down on the pier. The neutral axis moves down, and watch what happens.

The order flips! Now the cover spalls before the bars yield. Same pier, same materials, different axial load, different sequence of damage. So a method calibrated on a fixed sequence can simply get it wrong when the vertical shaking changes the axial load from moment to moment.

Put it together, and the thesis finds a three-fold inadequacy. The existing methods can't serve design, evaluation and inspection all at the same time.

One. In design. The codes describe damage as damage states, but the classical indices can't draw clean lines between those states with their numbers. Is point four spalling? Is it crushing? Nobody can say.

Two. In performance evaluation. The strain-based methods presume the order of damage, and we just watched the vertical component rearrange that order. So they don't carry over to tri-directional analysis.

Three. In post-earthquake inspection. In a computer, you can read the strain at one fibre and infer the rest. In the field, the inspector from our opening can't measure a strain inside the pier. They can only see cracks, spalling, exposed bars.

And here's the teaser. Chapter three builds something called the damage envelope, and a new damage index where the whole-number part tells you which damage states happened, and the decimal part tells you how far into the last one you are. One number that an inspector, a designer and an analyst can all read. Pretty clever, right?

Quick recap. Six damage states, which codes use to grade damage. Classical indices squeeze damage into one number, and Park and Ang is the favourite, but only for one or two directions. Strain methods presume an order of damage that axial load can flip. And so, a three-fold inadequacy, which chapter three sets out to fix.


## C2S17_RiskEvaluation  (starts at 02:02:00)

Now we can say how damaged a pier is. But a designer has to decide before any earthquake has happened. So the real question isn't how damaged. It's how likely. In everyday English, risk just means something bad might happen. In earthquake engineering, it's precise: the probability of exceeding a specific performance level, like a damage state.

And that risk is a convolution of two things. The hazard, how hard and how often the ground shakes here. And the vulnerability, how easily this bridge gets damaged by that shaking.

Remember uniform hazard from section two point four? The hazard is built so that the design spectrum has the same chance of being exceeded at every natural period. And the country is split into earthquake zones, which have different shaking at that same chance.

Bridges are sorted into categories by how bad their failure would be. Critical bridges should face the lowest risk: they shouldn't be damaged at all. Normal bridges may be damaged, but must not collapse, so they're allowed the highest risk. Important bridges sit in between.

Let's build equation two point ten ourselves. It's only three steps. An earthquake with a return period T R has a chance of one over T R of being exceeded in any one year.

So the chance it is not exceeded in one year is one minus one over T R.

Treat the years as independent. The chance it's never exceeded in T D years is that, multiplied T D times: raised to the power T D.

And the chance it is exceeded at least once is one minus all of that. That's equation two point ten.

Flip it around and you get the famous numbers. Ten percent in fifty years? A return period of 475 years. Five percent: 975. Two percent: 2475. So that four seventy five you keep hearing about isn't magic. It's just ten percent in fifty years.

Figure two point thirty seven plots that equation. Design life T D along the bottom, return period up the side, and one curve for each probability of exceedance.

The draft Indian code, I S eighteen ninety three of twenty twenty five, uses three of these points at fifty years. Four seventy five years for Normal bridges, nine seventy five for Important, and twenty four seventy five for Critical. The more critical the bridge, the rarer the earthquake it's designed for.

Some codes talk in return periods, some in probabilities, but they all follow this rule. They just pick different design lives: fifty years in the Indian draft, seventy five in AASHTO, C S A and CALTRANS, and a hundred in New Zealand.

Why does the return period climb with design life?

Because a longer life gives the earthquake more chances to happen. If you still want only ten percent over a hundred years, each single year has to be safer, so you design for a rarer, stronger earthquake.

Earthquakes are low-probability, high-consequence events, so we need probabilistic answers. There are two flavours of risk. Conditional risk says: suppose an earthquake of this intensity happens. What's the chance of reaching this damage state? Absolute risk drops the suppose. It counts every earthquake, weighted by how likely it is at this location.

First, cloud analysis. Our example bridge has a period of zero point eight seconds, and we want its performance at an intensity of zero point seven g. We pick records whose intensity is already near that, say zero point five to one g, and we don't scale them at all.

Run the analysis, plot every result, and you get a scattered cloud: that's the name. Now we assume demand is lognormal, so we fit a straight line by least squares, in log-log space. Yielding happens at a drift of two hundred millimetres.

At zero point seven g, the line gives a median drift, and the scatter around the line gives the spread. That defines a lognormal distribution, drawn sideways here. The area above two hundred millimetres is the conditional risk of yielding: 55% for our toy cloud. The thesis's example gives fifty seven percent.

Cloud analysis: what's good and what's risky?

The good part: the records aren't scaled, so they keep their real character. The risky part: the whole thing leans on a straight line. Over a narrow range of intensity, fine. Over a wide range, the median and spread don't really follow a straight line, and the errors pile up.

Single stripe analysis takes another route. Every record is scaled to exactly the intensity we care about, zero point seven g, and then analysed.

The results line up in one vertical stripe: hence the name. From the stripe we simply compute the median and the spread, fit a lognormal, and read off the chance of exceeding two hundred millimetres: 63% here, and sixty eight percent in the thesis's example. No regression line needed.

So is single stripe simply better?

It's more accurate, because there's no regression assumption. But every record has to be scaled, which brings in all the scaling headaches from part E. And since everything sits at one intensity, it only serves intensity-based evaluation.

Absolute risk is what uniform risk really needs, because it is about a category of bridges in a region, not one hypothetical earthquake. Equation two point eleven comes from the total probability theorem.

Read it slowly. For every intensity level, take the chance of reaching the damage state at that intensity: that's the fragility function, from our nonlinear analyses. Multiply by how often that intensity happens at location L: the slope of the hazard curve. Then add it up over all intensities.

The hazard part we already have, from equation two point five for a site-specific study, or two point eight from a code. The fragility part has to come from nonlinear response history analysis. And there are two popular ways to do it.

Multiple stripes analysis simply repeats the single stripe at several intensity levels. Here, six levels, twenty records each. Red dots crossed two hundred millimetres, blue ones didn't.

Two ways to turn stripes into a fragility. Parametric: fit a lognormal to each stripe, and read the chance of passing two hundred millimetres. Those are the hollow pink circles. Empirical: just count. At the first level, 0 of twenty records yielded. At the fourth, 18 of twenty. Those are the solid blue dots.

They land more or less on top of each other. But counting is simpler, and makes no assumption about the distribution. And look at the stripes on the left: their spread grows with intensity. So the straight-line assumption of cloud analysis doesn't hold across a wide range.

Now we need a smooth curve through those points. The best tool is maximum likelihood estimation. Each record either reached the damage state or it didn't, a yes or no. So at each level, the count follows a binomial distribution. We pick the median theta and spread beta that make the counts we actually saw most likely. Here, theta comes out at 0.65 g and beta at 0.34. That green curve is the fragility function.

Why binomial likelihood, not a least squares fit?

Because the data is yes or no. Damage state reached, or not. A binomial count describes exactly that kind of data, so it gives each stripe the weight its records deserve, instead of treating probabilities like ordinary measurements.

Incremental dynamic analysis works the other way round. Take one suite of records. Scale each one up, step by step, running an analysis every time, until it pushes the pier past the damage state. Join the points and you get one I D A curve per record.

A small detail the thesis is proud of: it puts intensity on the horizontal axis and demand on the vertical one, the opposite of most papers. Why? Because demand depends on intensity, and the independent variable belongs on the x axis. Mathematicians everywhere nod.

Mark where each curve crosses two hundred millimetres: the blue dots. Below any intensity, count how many records have already crossed, divide by the total, and you get the empirical fragility points. Fit a lognormal, and there's the fragility curve: median 0.60 g, spread 0.55.

IDA is so neat. What's the catch?

The catch is that the same records get scaled to every intensity. But real small earthquakes and real big ones are different animals: different duration, different frequency content. Scaling a small one up five times doesn't make it a big one. Fixes include truncated I D A with maximum likelihood, or multiple stripes with a fresh record set for each level.

Let's line them up. Cloud and single stripe give conditional risk at one intensity. Multiple stripes and I D A give the whole fragility curve, which feeds the absolute risk of equation two point eleven. Multiple stripes is the most realistic, at the price of more effort. And cloud analysis is also used for fragility, if you have a big enough set of records to cover a wide range.

Let's use equation two point ten. A design life of fifty years, and shaking with a return period of two thousand four hundred and seventy-five years. What's the chance it is exceeded during the design life? Grab a calculator.

One minus, one minus one over two four seven five, to the power fifty. That's zero point zero two, about two percent. Do the same with four hundred and seventy-five years and you get about ten percent. Those are the two classic design levels.

Quick recap. Equation two point ten links probability, design life and return period. Conditional risk comes from cloud or single stripe analysis. Absolute risk, equation two point eleven, needs a fragility curve, from multiple stripes with maximum likelihood, or from I D A.


## C2S18_GapsObjectivesScope  (starts at 02:13:22)

We've walked through two hundred years of earthquake engineering in one chapter. So, what's missing? Gap one. Codes design for uniform hazard. But as we saw in chapter one, uniform hazard does not give uniform risk. Bridges have different capacities, and hazard curves have different shapes in different regions.

Gap two. Designing so that every bridge in a category has the same risk, for single-column piers, is barely explored. And performance-based design needs several rounds of revisions, but nobody tells you how to cut them down.

Gap three. Doing all of this with all three components of shaking at once is even less trodden.

And with tri-directional analysis, three specific challenges stand in the way. How to identify and quantify damage. How to select and scale the ground motions. And which intensity measure gives the most efficient fragility. Plus, the three-fold inadequacy we met a moment ago.

Figure two point forty two puts the whole thesis in one table. Risk equals hazard times vulnerability. What do codes expect? Risk that's the same for every bridge in a category, in every zone. The hazard is uniform across regions and periods.

Status? The hazard part is done: it really is uniform. But the risk is not uniform, and neither is the vulnerability. So if risk must be equal, and hazard is fixed, there's only one knob left to turn. The vulnerability. In other words, the structural design.

And that's the fix: design recommendations specific to each bridge category, and each zone.

So the thesis focuses on the structural design of single-column R C piers, through three design parameters. The axial load ratio: how hard the deck presses on the pier, relative to its strength.

The percentage of longitudinal reinforcement: the vertical bars that carry bending.

And the percentage of transverse reinforcement: the hoops that confine the core and hold the bars from buckling. Remember Mander's model? This is where it pays off. The goal: prescribe these three for each zone and each category, so that risk comes out uniform across the country.

So, the aim: a category-wise uniform risk-based earthquake-resistant design procedure for single-column R C piers, using tri-directional nonlinear response history analysis. Four objectives get us there. One: a way to identify and quantify damage that works for risk, and also for design, evaluation and inspection. That's the three-fold inadequacy, solved. Chapter three.

Two: methods to scale ground motions for tri-directional analysis, and find the most efficient one.

Three: a design procedure that delivers uniform risk, with strategies to cut down the revisions.

And four: specific design recommendations for Indian bridge piers that engineers can use straight away. Not just a paper result, a practical tool.

Finally, the scope: exactly what kind of bridge is studied. Here's a sketch, like figure two point forty three. A straight, horizontal bridge, with simply supported box girder spans of twenty metres, on modern bearings: restrained, guided, and free. Each pier is a single column, slender, with height more than three times its width.

And the fine print. Square solid sections, bending in single curvature, governed by flexure, loaded concentrically. The damage method itself is wider: it also handles eccentric loads, and rectangular and circular sections. Concrete grade M thirty five, steel Fe five hundred.

Hard rock underneath, so an open foundation with a fixed base and no soil-structure interaction. Traffic from a one-way, three-lane road on a twelve metre carriageway, plus dead loads. Shear failure is still checked, even though the piers are flexure-governed.

And the risk estimates are semi-probabilistic: the only spread considered is record-to-record variability of the ground motions. The examples focus on collapse risk, but the procedure works for any damage state.

Why fence the scope in so tightly?

Because every extra variable multiplies the number of tri-directional analyses, and each one is expensive. Fixing the rest lets the effect of the three design knobs shine through. The method stays general. Only the recommendations are specific.

And that's chapter two! Look how far we've come. Design codes and their design earthquakes. Hazard, deterministic and probabilistic. How to model a pier, right down to the stress-strain laws. How to push it and shake it. And finally damage, risk and fragility, and the gaps this thesis fills.

Chapter three opens with a quote from Mete Sozen. Damage assessment is not about pointing fingers. It's about learning, evolving, and protecting lives. Next time, we build the damage envelope, and that clever new damage index. See you there!
