# Bridge Pier Thesis Chapter 1 Introduction: narration script


## C1S00_Opening  (starts at 00:00:00)

Welcome. This is a lecture series on one PhD thesis, from start to finish. The thesis is called Uniform Risk-Based Earthquake-Resistant Design of Single-Column R C Bridge Piers, involving Tri-directional Nonlinear Analysis. It was written by Trishit Chandra at I I T Madras, in 2025.

Every word in that title will matter, and by the end of the series you will be able to explain each of them. Uniform risk. Earthquake-resistant design. Single-column piers. Tri-directional. Nonlinear. Let me underline them one by one, because each is a promise of something we will learn.

This first video covers Chapter One, the Introduction. It is short in the thesis, about ten pages, but it carries the whole motivation of the work. So we will go slowly, and wherever the thesis assumes something you may not have met yet, like inertia forces, random processes, backbone curves or probability of exceedance, we will stop and build it from the ground up.

Here are today's learning objectives. By the end of this lecture you should be able to do six things. Explain why earthquake loading is different from every other loading. Write the equation of motion for a structure on shaking ground, and say what each term means. Tell the two kinds of uncertainty apart, and stationary from non-stationary processes. Describe the design philosophy of damage permitted, no collapse, and what it costs. List the reasons bridges are more vulnerable than buildings. And define risk-targeted and uniform risk-based design. Keep these six in mind; we will tick them off as we go.

The chapter opens with a famous quotation from Newmark and Rosenblueth, two founders of earthquake engineering. Earthquake engineering is to the rest of engineering what psychiatry is to the rest of medicine: a study of pathological cases, to gain insight into the structure of normal beings.

What does that mean for us? Under everyday loads a structure is calm. It stays elastic, nothing cracks, and its hidden weaknesses stay hidden. An earthquake is the extreme case. It pushes the structure to its limits, and suddenly you see where it is strong and where it is weak.

So why should a student of structures care about this?

Because an earthquake is a stress test of the whole structure. The thesis says it plainly: the core intent of earthquake engineering is to understand how a structure behaves and to identify its strengths and weaknesses. Those lessons, about load paths, about ductility, about which element fails first, improve design whatever the loading is.


## C1S01_EighteenLoads  (starts at 00:02:53)

Section one point zero asks a simple question. Why is earthquake loading special? To answer it, the thesis first lists every loading that can act on a structure. It counts eighteen of them.

Here they are. Dead load, imposed load, snow, earth pressure, construction load, prestress, wind, liquid pressure, machine vibration, blast and impact. Then creep, shrinkage, elastic shortening, solar temperature, fire, earthquake, and foundation settlement.

The first way to sort them is by their type of action. Some loadings act as forces. Others act as imposed displacements, or deformations. The thesis calls these two families force loads and displacement effects. This is Table one point one.

Take a simple cantilever, a column fixed at the base. On the left, I push its top with a known force P. That is a force load. I decide the force. How far the top moves is then the structure's business. It depends on the stiffness.

On the right, I do something different. I take hold of the ground and move the base sideways by a known amount, delta. That is a displacement effect. I decide the movement. The force that develops is now the structure's business: it is the stiffness times the deformation it is forced into.

Does a displacement effect always create a force?

No, and this is a lovely subtlety. A displacement effect creates force only when the structure is not free to follow the movement. A free steel bar that warms up simply gets longer, and carries no stress at all. Clamp both ends, and the very same warming produces a large compressive force. So with displacement effects, the force depends on the structure, not just on the load.

Now the table. Eleven force loads on the left: dead, imposed, snow, earth pressure, construction, prestress, wind, liquid pressure, machine vibration, blast and impact. Seven displacement effects on the right: creep, shrinkage, elastic shortening, solar temperature, fire temperature, earthquake, and foundation settlement.

Look where earthquake sits. Not with wind, which pushes on a structure, but with settlement and shrinkage. Earthquake is a displacement effect.

Why is an earthquake a displacement effect and not a force?

Because the earthquake never pushes on the structure directly. What the fault rupture sends out is ground motion. The ground under the foundation moves back and forth, and drags the base of the structure with it. The mass on top wants to stay where it is, so it lags behind, and the column bends. Every force in the structure comes from its own mass and its own stiffness reacting to that imposed movement.

Watch. The ground moves to the right, the base follows, and the mass is left behind for an instant. The column bends, and that bending is where the force comes from. Then the mass catches up and overshoots, and the story repeats.


## C1S02_StaticDynamic  (starts at 00:06:11)

The second way to sort loadings is static versus dynamic. The thesis gives the rule: it depends on the magnitude of the inertial effects caused by the rate at which the load is applied. If inertial effects are small, the load is static. If they are significant, the load is dynamic. To really understand that sentence, we need Newton's second law and one equation of motion.

Picture a bridge pier carrying a deck. Almost all the mass is in the deck, up at the top. The column is the spring that holds it. So we lump everything into one mass, m, on top of one spring of stiffness k. One mass, moving sideways: a single degree of freedom. We call it an S D O F system.

Newton's second law for that mass gives the equation of motion: m times the acceleration, plus c times the velocity, plus k times the displacement, equals the applied load p of t.

Each term is a force. m u double dot is the inertia force: the resistance of the mass to being accelerated. c u dot is the damping force, energy lost to friction and cracking. k u is the elastic restoring force from the bent column. And p of t is the load. The equation says the load is shared between these three.

So when is a load 'static'?

When the load changes so slowly that the mass hardly accelerates. Then the inertia term m u double dot is tiny, the damping term is tiny too, and the equation collapses to k u equals p. The spring alone carries the load, exactly as in your static analysis courses. But when the load changes quickly, the acceleration is large, the inertia force is large, and we cannot ignore it. That is a dynamic load.

But slow compared to what? Every structure has its own clock. Pull the mass aside and let go, and it swings back and forth at its natural circular frequency, omega n, equal to the square root of k over m. The time for one full swing is the natural period, T n, equal to two pi times the square root of m over k.

A heavy deck on a slender column has a long period. A light, stocky structure has a short period. A load is 'slow' if it builds up over a time much longer than T n, and 'fast' if it builds up in a time comparable to, or shorter than, T n.

Here is the classic experiment. Apply a load that rises in a straight line from zero to a final value p zero, over a rise time t r, and then stays constant. The static answer would be p zero over k. I plot the displacement divided by that static value.

Green: the load takes four natural periods to build up. The structure follows it almost perfectly and settles at one. That is static behaviour. Blue: rise time equal to one period. Interesting, still exactly one. Amber: half a period, and the response overshoots to about one point six. Red: the load appears almost instantly, and the displacement shoots to two, twice the static value, and keeps oscillating. Same final load, very different peaks. The only thing that changed was the speed.

For this ramp load, the peak can be written exactly. The dynamic amplification factor is one plus the absolute value of sine of pi t r over T n, divided by pi t r over T n. As t r over T n grows large, the second term dies away and we recover the static answer of one. As it shrinks to zero, the term tends to one, and the factor tends to two.

A second classic case is a load that oscillates like a sine wave, with frequency omega. The steady-state amplitude, divided by the static displacement, is the deformation response factor R d. Here xi is the damping ratio: the damping as a fraction of the critical damping that would stop all oscillation.

Three regions. On the far left, the load is slow, omega much less than omega n, and R d is one: static. On the far right, the load is so fast that the mass cannot follow it at all, and the response becomes small. And in the middle, when the loading frequency matches the natural frequency, we get resonance. With five percent damping the response is ten times the static value, which is off the top of this plot. This is exactly why earthquakes with energy near a structure's natural period are so dangerous, and why damping matters so much. Keep this picture in mind: it is the seed of the response spectrum, which we will meet in Chapter Two.

Now let us write this equation for an earthquake. No one pushes on the mass. Instead, the ground moves by u g of t. The total displacement of the mass is the ground movement plus the deformation of the column, u.

The spring and damper only feel the relative movement, u. But Newton's law cares about the true, total acceleration of the mass. So the inertia force uses u t double dot, and there is no external force on the right-hand side at all.

Substitute u t double dot equals u g double dot plus u double dot, and move the ground term to the right. We get m u double dot plus c u dot plus k u equals minus m times the ground acceleration.

Then isn't the earthquake a force after all?

It looks like one, but notice what kind of force it is. Minus m u g double dot is an effective force. Nobody applies it. It is the bookkeeping that appears when we describe the motion relative to the moving ground. And it is proportional to the structure's own mass. A heavier deck gets a bigger effective force from the very same earthquake. The actual internal force, k u, depends on how the structure's own stiffness and damping respond. That is precisely what it means for the earthquake to be a displacement effect.

With that in hand, Table one point two sorts all eighteen loadings. Static loadings on the left: dead load, imposed load in buildings, snow, earth pressure, construction, prestress, liquid pressure, and all the slow displacement effects, creep, shrinkage, elastic shortening, solar temperature, settlement and fire. Then the dynamic loadings, split into two groups we will study next: deterministic ones, and random ones.

Notice that imposed load appears twice. Is that a mistake? No. The same name can be static in one context and dynamic in another. In a building, imposed load means people, furniture and equipment, which hardly ever cause real dynamic action. On a bridge, imposed load means moving vehicles, which do. Context decides. The same is true of earth pressure, construction and liquid pressure loads, which also appear in both columns.

And in the random column, only two names: wind and earthquake. Those are the two most random dynamic loadings. Hold on to them; they are about to be compared head to head.

Let me check that this has landed. A pier has a natural period of one second, and the ground shakes harmonically at one hertz. What happens, and what limits the response?

This is resonance. The forcing frequency equals the natural frequency, so the stiffness and inertia terms cancel. Only damping is left to limit the response. The amplification becomes one over two zeta, which is about ten for five percent damping. That is why real ground motions, with energy near a pier's period, are so dangerous.


## C1S03_DeterministicRandom  (starts at 00:14:25)

Among dynamic loadings, the thesis draws one more line. If the variation of the loading in time has a recognisable pattern throughout its duration, the loading is deterministic. If it has no recognisable pattern, it is random. This is Figure one point one.

Deterministic first. The upper-left curve is periodic: it repeats itself exactly after a fixed interval, like the force from an unbalanced rotating machine. Know one cycle, and you know the whole history. You can write it as a function of time, F of t plus T equals F of t.

The lower-left curve is aperiodic. It does not repeat, but it still has a clear, describable shape. A blast pressure, for example: a sudden peak, a decay, a small negative phase, and then nothing. Impact loads are similar. We can still write a formula for it, so it is still deterministic.

Now the right side. Random loading. There is no recognisable pattern. At any instant, you cannot say what the next value will be. Here are three records of the same kind of random loading. Same process, same statistics, three completely different histories.

If a random load can never be predicted, how can we design for it?

We stop trying to predict the exact history. Instead, we describe it with statistics: its mean, its variance, its probability distribution, its frequency content. Then design asks a probabilistic question: how likely is it that the load, or the structural response, will exceed some level? That single change of question is the seed from which the whole risk-based design of this thesis grows.

A quick check. Which of these four is a random dynamic loading? A machine running at constant speed, a blast wave from a known charge, wind on a long-span deck, or the self-weight of the deck?

The answer is c, wind. Its future history cannot be predicted, only described statistically. The machine is periodic and deterministic. The blast is deterministic but aperiodic. And self-weight is static.


## C1S04_Uncertainty  (starts at 00:16:52)

Next, the thesis makes a point that sounds obvious but has deep consequences. All eighteen loadings, and all our estimates of them, carry uncertainty. Some more than others. So we can never be one hundred percent sure about a particular estimate of a loading's intensity.

Before we classify uncertainty, we need a tool to describe it. Suppose I measure the wind speed at one location, again and again, thousands of times. Each measurement is a little different. A quantity like that, whose value we can only describe by its chances, is called a random variable.

Plot how often each range of values occurs, and scale the bars so their total area is one. With more and more measurements, the jagged histogram settles onto a smooth curve. That curve is the probability density function. The area under it between two values is the probability that the variable falls between them.

Two numbers summarise it. The mean, mu, is the centre, the long-run average. The standard deviation, sigma, is the typical spread around the mean; its square is the variance. Remember these words, mean, variance and distribution. The thesis will use them in a moment to separate wind from earthquakes.

And one more idea that we will use again and again. The area in the far right tail, beyond some value, is the probability that the value is exceeded. Structural safety lives in these tails.

The thesis names two sources of uncertainty. Aleatory uncertainty comes from the natural randomness of the loading itself. The word comes from the Latin for a die. It is inherent, and it cannot be reduced. However carefully you study a fair die, you still cannot predict the next throw.

Epistemic uncertainty comes from our insufficient knowledge about the loading: our imperfect understanding and characterisation of it. The word comes from the Greek for knowledge. This kind can be reduced, by collecting more data or by building better models.

The thesis's example of aleatory uncertainty is the wind. Measured wind speed fluctuates rapidly and arbitrarily from one instant to the next. No amount of study will let you predict the gust at the next second. That randomness is part of nature.

For epistemic uncertainty, the thesis gives a striking example. At a certain location, ten years of measurements show a maximum wind speed of eighty-eight kilometres per hour. Each bar here is the strongest wind of one year. The numbers are illustrative, but the story is the thesis's.

If we designed for eighty-eight, we would feel safe. But historical records suggest that wind speeds of more than one hundred and fifty kilometres per hour can occur within two to three centuries. Let me run the clock forward.

Why did ten years of data mislead us so badly?

Because rare events are rare. A ten-year record will almost never contain the kind of wind that comes once in two hundred years. So the largest value we have seen is a gross underestimate of what is possible. Nothing about the wind changed between year ten and year two hundred. What changed is how much we know. That is why this is epistemic uncertainty, and why it can be reduced, by longer records, by historical data, and by better physical models.

Here is the same idea as a picture. The amber curve is the true distribution of the annual maximum wind. Nobody knows it exactly. Every time we estimate it from a finite record, we get a slightly different curve. With ten years of data, the estimates scatter widely. With fifty, less. With two hundred, they hug the truth. The aleatory scatter, the width of the amber curve itself, never goes away. The epistemic scatter, the disagreement between the estimates, does.

The lesson the thesis draws is simple. It is of prime importance to account for uncertainties, both kinds, if we want real confidence in our estimates of loading intensity. Hold on to that. It is exactly what risk-based design will do.


## C1S05_Stationarity  (starts at 00:21:20)

Among all eighteen loadings, earthquake and wind are the two most random dynamic loadings. So why does the thesis call earthquakes special, and not wind? The answer comes from the theory of random vibrations, and one word: stationarity. To understand it, we need one more tool, the random process.

A random variable was one number with a distribution. A random process is a whole function of time with a distribution. Think of four anemometers in four identical storms, or the same storm on four different days. Each gives a different history. The collection of all possible histories is called the ensemble.

Now freeze time at one instant, t one, and look down the ensemble. Across all the histories, the values at that instant have a mean and a variance. This is the ensemble mean, written E of v of t. Now slide the instant along. For wind, the ensemble statistics stay essentially the same: the mean wind speed and the spread of gusts around it do not depend on which instant you pick.

A process whose statistical parameters, mean, variance, distribution, do not change with time is called stationary. Time-invariant statistics.

Figure one point two puts the two side by side. On the left, wind velocity. It fluctuates randomly about a mean that is flat: the expected value E of v of t is constant in time. Wind is a stationary random process.

On the right, the ground acceleration of an earthquake. It starts quietly, builds up to a strong-motion phase lasting a few seconds, and then decays. The statistics of this process, the level of shaking that you should expect, its variance, change drastically from one instant to the next. The thesis marks this time-varying statistic as E of a of t. An earthquake is a non-stationary random process.

Here is a simple way to model what we just saw, and it explains the word non-stationary nicely. Take a stationary random signal, w of t, and multiply it by a deterministic envelope function, e of t, that rises, stays flat, and decays.

The product has a variance equal to e of t squared times the variance of w. Since e of t changes with time, the variance changes with time. That is non-stationarity in its plainest form. Real earthquakes are even harder: their frequency content also drifts during the shaking, with quick high-frequency waves arriving first and slower waves later. So both the amplitude and the frequency content are time-varying.

Now we can put the whole argument together, exactly as the thesis does. Of the eighteen loadings, seven act as displacement effects. Of those seven, only one is dynamic. That one is random. And it is non-stationary. One loading survives every filter: the earthquake.

And why does that demand a different design approach?

Because each filter removes one of our usual comforts. Non-stationary randomness is highly complex to characterise, even with sophisticated statistical tools. And because it is a displacement loading, the forces it creates depend on the structure itself, on its stiffness, strength and mass. The comfortable logic of conventional design, take a known load and check the strength, no longer fits. Earthquakes, the thesis concludes, require special attention among all eighteen loadings, and earthquake-resistant design needs a different approach.

Check your understanding. Why do we call an earthquake ground motion non-stationary, while a few minutes of steady wind can be treated as stationary?

Because the statistics of the earthquake change with time. Its intensity builds up, stays strong for a few seconds, and then decays, and its frequency content shifts too. Over a few minutes, steady wind keeps roughly the same mean and variance, so its statistics do not depend on when you look.


## C1S06_History  (starts at 00:25:43)

Section one point one turns from loading to design. It opens with a short history. Over the past one hundred and fifty years, earthquake-resistant design has grown from a practice based on observation into a sophisticated engineering method.

In the late nineteenth century, pioneers like Robert Mallet and John Milne laid the groundwork, by applying the young science of seismology to structural design. The thesis cites Reitherman's history of the field for this.

The twentieth century brought rapid progress, driven, sadly, by destruction. The 1906 San Francisco earthquake,

and the 1923 Kanto earthquake in Japan, motivated formal earthquake-resistant design Standards and better methods of analysis.

After the Second World War, computers and experiments changed everything. Response spectrum analysis, which grows straight out of the resonance curve we drew earlier, and shake table testing, where real structures are shaken in the laboratory, refined the design approaches.

By the end of the twentieth century, earthquake-resistant design had become an internationally recognised discipline, supported by universities, research institutes and Standards organisations. That is the field this thesis belongs to.


## C1S07_DesignPhilosophy  (starts at 00:27:06)

Section one point one point one is about design philosophy. Traditional design focused on preventing failure, and it assumed the loads to be deterministic. Pick a load, multiply it by a safety factor, make sure the member stays strong enough. That works well when the uncertainty is mild, or when the variability can be characterised.

For earthquakes, neither is true. The uncertainty is large, and the variability cannot be characterised. So what should we do?

To talk about damage, we need one picture that every chapter of this thesis uses. Take a pier and push its top sideways, slowly, with a force V. Record the top displacement, delta. Plot V against delta. The curve you get is the force-deformation curve, also called the backbone curve, or the pushover curve.

First, the elastic stage. The pier behaves almost like a spring. The concrete cracks on the tension side and the slope drops slightly, but if you let go, the top comes back.

Then yield. The longitudinal steel bars near the base, where the bending moment is largest, start to yield. Beyond this point the slope flattens dramatically. The pier keeps moving, but its resistance grows only slowly.

The resistance reaches its maximum. That peak is the lateral force capacity, V c. By now the base has formed a plastic hinge: a short zone where the steel yields repeatedly and the concrete cover begins to spall.

After the peak, the curve goes down. The core concrete crushes, bars may buckle, and the resistance falls. The pier can still move further, but it carries less and less force. At some point it can no longer hold itself up. That displacement is the lateral displacement capacity, delta c. Beyond it, collapse.

Here is the backbone curve again, in blue. Now suppose a severe earthquake demands a displacement of four and a half units. If we wanted the pier to stay elastic, undamaged, all the way there, it would have to follow the red line. It would have to resist a force more than four times its actual capacity.

That means a much bigger column, a much bigger foundation, far more steel and concrete, all for an event that may never happen during the bridge's life. The thesis puts it simply: designing structures to remain elastic, or undamaged, during severe earthquakes is not always feasible, because it would require resources beyond what is practical.

So the modest, practical approach is to permit controlled damage, without collapse. That principle is the foundation of earthquake-resistant design. The thesis calls it damage-permitted-no-collapse design.

Why does 'damage-permitted' work for earthquakes, but not for, say, a heavy load?

The thesis's answer is the one we prepared in the first part. An earthquake is a displacement loading. A displacement loading lets the structure use its inelastic reserve, even beyond the peak of the curve. A force loading does not. Figure one point three makes this precise.

On the left, displacement loading. The earthquake imposes a displacement demand. Suppose the demand is before the peak: delta pre d. We go along the axis to delta pre d, up to the curve, and read the force that develops: V pre d. The pier is damaged a little, but not collapsed.

Now a bigger earthquake. The demand goes past the peak, to delta post d. Is that a problem? Not necessarily. The earthquake just needs the pier to reach that displacement. The pier gets there, carrying a smaller force, V post d, which is simply whatever the curve gives. As long as delta post d is less than delta c, the pier has not collapsed. Badly damaged, perhaps, but standing.

On the right, force loading. Now the load is a force, like a heavy weight. A force below the peak, V pre d, is fine. Go horizontally across at that force until you meet the curve; the pier settles at that displacement. Not collapsed.

But now try to continue the loading past the peak. Ask the pier to carry a force V post d on the descending branch. Can it? Think about what happens just past the peak. The weight is still pushing with its full force, but the pier's resistance is now dropping. The pier cannot push back hard enough, so it moves further, which makes its resistance drop further, which makes it move further still. There is no point of equilibrium. The structure runs away along the curve to collapse.

Then how do laboratories ever measure the falling branch?

Good question, and the answer confirms the whole idea. Testing machines are run under displacement control. The actuator imposes the displacement step by step, and the machine measures whatever force the specimen offers. That is how the descending branch is traced. Under force control, the specimen would run away at the peak, and the falling branch would never be seen.

So the conclusion of Figure one point three: since an earthquake imposes displacement demands, the inherent inelasticity of the structure, even past its peak strength, can be used. A force loading cannot be continued once the peak is reached.


## C1S08_ForceDemand  (starts at 00:32:49)

There is one more consequence of displacement loading, and it is subtle. Since the earthquake imposes displacement demands, the force demand it induces depends on the structure's own capacity, its backbone curve.

Take four structures, with four different backbone curves: different stiffness, different strength. Subject all four to the same displacement demand, delta d.

Read the force each one develops at that displacement. Four different forces: V one d, V two d, V three d, V four d. Same earthquake displacement, four levels of force demand. The strong, stiff structure attracts a big force. The weaker one attracts a small force.

Why is this such good news for designers?

Because it means strength is, to a large extent, our choice. If the earthquake only asks for a displacement, we can choose a lower strength, and the structure will simply attract a lower force, provided it can deform that far without collapsing. That is the idea behind reduced-force design, used in today's state-of-practice force-based earthquake-resistant design.

Let me show you how the codes turn this into numbers. This is background beyond the chapter, but you need it for Chapters Two and Five. Researchers observed, as early as Veletsos and Newmark around 1960, that for structures that are not too stiff, the peak displacement of a yielding structure is roughly the same as that of an elastic structure with the same initial stiffness. This is called the equal displacement approximation.

So the elastic structure reaches delta d with force V e. A structure with half the strength yields at half the force and then flows plastically, but ends up at about the same delta d. A quarter of the strength, the same story.

The ratio of the elastic force to the yield strength is the response reduction factor, R. The ratio of the peak displacement to the yield displacement is the ductility demand, mu. Under the equal displacement approximation, R is about equal to mu. And so codes let you design for V e divided by R, a much smaller force, on one condition: the structure must have the ductility, the displacement capacity, to reach delta d without collapsing. That is why seismic codes insist on careful detailing, such as closely spaced confining hoops in the plastic hinge zone.

Let us put numbers on it, as a worked example. Suppose an elastic pier would need one thousand kilonewtons to stay elastic, and would reach a peak displacement of forty millimetres.

The code allows a response reduction factor of four. So we design the pier for one thousand divided by four, two hundred and fifty kilonewtons.

With the same initial stiffness, the weaker pier yields at a quarter of the displacement, ten millimetres.

But by equal displacement it still reaches forty millimetres. So its ductility demand is forty over ten, four, equal to R. Seventy-five percent of the force has been saved, and the price is a pier that must deform four times beyond yield without collapsing.

Keep in mind that this reduced-force design is exactly what the thesis will question later: does a pier designed this way end up with an acceptable, and uniform, risk of collapse? The thesis also notes that the approach to allowing damage in bridges is different from the conventional approach for buildings. That comparison is next.


## C1S09_BridgesBuildings  (starts at 00:36:34)

Section one point one point two compares bridges and buildings. Globally, the most common building system is the moment-resisting frame, an M R F: beams and columns joined rigidly so that the joints transfer moments. For bridges, the most common substructure varies from country to country, even region to region, depending on available space, local practice, economy and aesthetics.

In India, single-column bridge piers are becoming increasingly common, at least in urban cities and towns. The reason is space. A flyover built over a busy road must leave the road below usable. One slim column in the median takes far less room than a row of columns.

The thesis then lists seven fundamental differences in earthquake behaviour and design between an M R F building and a single-column bridge pier. Let us take them one at a time.

One. Configuration. Bridges span horizontally, while buildings span vertically. A building stands on one compact foundation, so the whole base moves together. A bridge stretches over hundreds of metres. Seismic waves travel through the ground at a finite speed, so they reach each pier at a different time, and soil conditions under each pier can differ. The supports are shaken differently. This is called non-uniform multi-support excitation.

In a building this effect is far less common. For a long bridge, it means the piers are not all doing the same thing at the same moment.

Two. Vibration units. Modern bridge decks sit on bearings. Bearings let the deck slide or rotate in some directions while holding it in others. So along each of the three orthogonal directions, longitudinal, transverse and vertical, a different set of parts moves together as one vibrating unit. Each direction then has its own seismic weight and its own load path. A typical building, by contrast, vibrates as a single unit in all three directions.

For example, a single-column pier with the deck it carries can respond as a unit in the transverse direction, while in the longitudinal direction, sliding bearings may let the deck move relative to the pier. Different mass, different stiffness, different path for the force to reach the ground. That is why this thesis insists on looking at all three directions at once.

Three. Natural modes. A structure with many masses has many natural ways of vibrating, called modes, each with its own shape and its own period. A bridge with a bearing-supported deck on a single-column pier is close to the single-degree-of-freedom system we drew earlier: heavy mass on top, one column. It vibrates primarily in its fundamental mode. A mid- to high-rise building has mass at every floor, and several of its modes take part in the response.

This is good news for the bridge engineer. A single-column pier can be understood, and analysed, far more simply than a tall building. It is one of the reasons this thesis can afford very detailed nonlinear analysis of many piers.

Four. Damping. Damping is the loss of energy in each cycle of vibration: friction at cracks and joints, rubbing between partition walls and the frame, cladding, finishes. Buildings are full of these non-structural elements. Bridges have few or none. So bridges typically have lower damping than buildings.

Why does a small difference in damping matter?

Remember the resonance curve. Near resonance, the peak response grows roughly as one over two xi. Going from five percent to two percent damping can more than double the resonant response. The bridge simply holds on to more of its energy, cycle after cycle.

Five. Redundancy. A structure is redundant if it has more than one path to carry its loads, so that when one part yields, others pick up the load. A moment frame building has many beams and columns. A plastic hinge in one beam simply sends force elsewhere, and many hinges must form before the frame becomes a mechanism.

A single-column pier is a cantilever. It has no redundancy. When one plastic hinge forms at its base, it becomes a mechanism. There is no alternative load path that could help during inelastic behaviour. Everything rides on that one hinge.

Six. P delta effects. When a column carrying a vertical load P moves sideways by delta, the load is no longer directly above the base. It acts with a lever arm delta, and adds a moment P times delta at the base. That extra moment pushes the column further, and so it is destabilising.

Now compare a building and a bridge at the same drift ratio, theta, the sideways displacement divided by the height. For a building, theta is the inter-storey drift over a storey of about three metres. For a bridge pier, theta is the drift over the full pier height, often ten metres or more. The same theta then means a much larger delta, and so a much larger P delta moment.

Bridge piers are generally taller than building columns, so P delta effects are higher in bridge piers. And remember: after the peak of the backbone curve, P delta steepens the fall, bringing collapse closer.

Seven, and the most important for this thesis: the design principle. Buildings are designed by the strong-column-weak-beam principle. Columns are made stronger than the beams that frame into them, so that the damage, the plastic hinges, form in the beams. This spreads damage over many locations and gives the building its maximum displacement capacity.

In a bridge with simply-supported decks on single-column piers, the deck looks like a beam, but it cannot be the place of damage. Moments are not transferred through the bearings, so a damaged deck gains nothing. The bearings cannot be allowed to fail either, because a failed bearing can let the deck fall off its support: unseating. And foundations are never designed to be damaged, because repairing them after an earthquake is so difficult.

What is left? Only the pier. It is the one component that can provide the displacement capacity, and that is relatively easy to retrofit afterwards. So piers are designed to sustain damage without collapse. The plastic hinge at the base of the pier is the bridge's deliberate fuse. Everything else is protected by making it stronger than the fuse.

Why is this so central to the thesis?

Because it means that, for this kind of bridge, the bridge's fate is the pier's fate. If we can measure how damaged the pier is, we can measure how the bridge performs, and from that, its risk. That is why Chapter Three of the thesis is entirely about identifying and quantifying damage in R C bridge piers.

Let us collect the seven differences. Configuration, vibration units, natural modes, damping, redundancy, P delta effects, and the design principle. And the thesis's conclusion: owing to the displacement-based loading of earthquakes and the high uncertainty attached to them, design shifted from elastic design towards damage-permitted-no-collapse design, and for single-column bridges, all of that damage is concentrated in the pier.

Let us test that list. Which of these is not a reason a single-column bridge is more vulnerable than a building? Little redundancy, lower damping, many higher modes contributing, or larger P delta effects?

The odd one out is c. A bridge responds mostly in its fundamental mode; it is the building with many storeys that has important higher modes. The other three are genuine reasons for the extra vulnerability of bridges.


## C1S10_CollapseProof  (starts at 00:44:59)

Section one point one point three asks an uncomfortable question. Does no-collapse design ensure collapse-proof structures? The thesis's answer is no, and the reasoning is worth following carefully, because it leads straight to the idea of risk.

No-collapse design rests on one simple rule: the displacement demand from the earthquake, delta d, must not exceed the displacement capacity of the structure, delta c.

But neither number is known exactly. Given the high uncertainty in the earthquake hazard and in structural behaviour, our estimate of the demand is really a distribution, not a number. The capacity is uncertain too: material strengths vary, construction varies, our models are imperfect.

Where the two curves overlap, there is a chance that this particular earthquake demands more than this particular structure can give. That chance is the probability of collapse, the probability that delta d exceeds delta c. However far apart we push the curves, their tails still overlap a little.

Why not design for the maximum possible earthquake, and be done?

Because nobody knows what the maximum possible earthquake is. The thesis gives two reasons. The historical data on the largest earthquakes in a region are limited, exactly the epistemic problem we saw with ten years of wind records. And our understanding of fault mechanisms is still insufficient. So the maximum credible earthquake remains unknown, and designing a truly collapse-proof structure is theoretically unattainable. Even a design that accounts for every known uncertainty cannot guarantee safety with certainty.

What we can do is practical. A structure has a finite design life, say fifty or one hundred years. Within that life, we can ensure no collapse for a level of earthquake intensity that has a sufficiently low probability of being exceeded. Let me give you the standard tool for that, which is background you will need later.

Suppose earthquakes stronger than some intensity occur, on average, once every T R years. T R is called the return period, and one over T R is the mean annual rate of exceedance, lambda. If such events occur randomly and independently in time, which is the Poisson model, then the probability of at least one exceedance in t years is one minus e to the power minus t over T R.

Two famous numbers come from this formula. An earthquake with a return period of four hundred and seventy-five years has about a ten percent chance of being exceeded in fifty years. One with a return period of two thousand four hundred and seventy-five years has about a two percent chance in fifty years. You will meet these numbers in design codes all over the world.

But look at the curves. They never touch zero. However rare the design earthquake, the possibility of an earthquake exceeding the design intensity always exists.

And this leads to the critical question of the whole thesis. If the chance of collapse is never zero, what is the probability of collapse?

That question turns our attention to the risk of collapse, which can be quantified as a probabilistic estimate. Let me give you a preview of how, because Chapter Four is built on it.

Two ingredients. First, the seismic hazard curve of the site: how often, per year, each level of shaking intensity is exceeded. Stronger shaking, rarer. Plotted on a log scale, it falls steeply.

Second, the fragility curve of the structure: if shaking of a given intensity happens, what is the probability of collapse? Weak shaking, almost zero. Very strong shaking, almost certain.

Multiply the fragility by how frequently each intensity occurs, and add up over all intensities. The result is the mean annual rate of collapse: the risk.

Lambda C equals the integral of the probability of collapse given an intensity x, times the absolute slope of the hazard curve at x. Do not worry if this feels fast. We will build every piece of it slowly in Chapters Two and Four. For now, take away the key point of Section one point one point three: theoretical risk estimates are never zero, but they can be kept within acceptable limits. Those limits are subjective, and depend on several factors, which the thesis discusses in Section two point three of Chapter Two.

One question before we move on. Can a pier designed to the no-collapse philosophy have exactly zero probability of collapse?

No. The ground motion it will meet is uncertain, and so is its own capacity. The two distributions always overlap a little, so the probability of collapse is never zero. What design can do is keep it within an acceptable limit.


## C1S11_RiskBased  (starts at 00:50:07)

Section one point two, risk-based design. Besides the risk of collapse, the risks of other damage states may also matter: slight damage, moderate damage, extensive damage. And risk can be expressed in words that matter to people who are not engineers.

Fatalities, economic loss, downtime. These are the terms that owners, stakeholders and policymakers care about. They are the people directly accountable for the consequences of a structural failure, or responsible for policy before an earthquake and for decisions after it. The idea of risk-based earthquake-resistant design originated from exactly this need. The thesis gives the formal comparison of design approaches later, in Section two point one.

Section one point two point one compares two flavours of risk-based design. The first is risk-targeted design. Each owner or policymaker sets a specific target risk, and the structure is designed to achieve it.

The thesis's example. Two owners, two similar two-span single-column bridges, in the same location. One bridge is on a local road; the other is on a national highway. The first owner may be willing to accept a higher risk than the second. Why? Because of the relative importance of the roads. A national highway is a lifeline after an earthquake. This points to a practical need: design that depends on the category of the bridge.

This flexibility is the efficiency of risk-based design: it meets individual needs while keeping the fundamental principle of safety. But it has a side effect.

Imagine many national-highway bridges, each designed by risk-targeted design to its own owner's wishes. Place each on this axis, by its annual risk of collapse. Within the same category, the risks are scattered over two or three orders of magnitude. The thesis says it plainly: variability in risk among bridges of the same category compromises the category-wise uniformity in risk.

Uniform risk-based design asks for something stronger. For a given category, the risk must stay below an acceptable upper bound, and also above a target lower bound. Every bridge of that category then lands inside the same narrow band.

An upper bound is obvious. Why insist on a lower bound too?

The upper bound is about safety, and nobody argues with it. The lower bound is about uniformity. If some bridges of a category are far safer than the target, the risk across the category is no longer uniform, and the whole point of uniformity, being able to predict what an earthquake will do to the network, is lost. There is a resource argument too: over-designed bridges spend money that could have improved other parts of the network.

The thesis explains why category-wise uniformity in risk is essential, especially for post-earthquake recovery and budget allocation. Picture a region's road network, with highway bridges in red and local-road bridges in green.

With uniform risk in each category, the consequences of an earthquake can be anticipated in advance. Planners know roughly what fraction of highway bridges, and what fraction of local bridges, will need attention. That enables better preparedness, and efficient distribution of resources in the aftermath. Stakeholders can prioritise based on anticipated outcomes, rather than reacting impulsively to a random pattern of failures.

So the core intent of category-wise uniform risk-based design is not only to keep the risk below an acceptable upper bound, but also above a target lower bound, so that risk estimates stay uniform for a given category.


## C1S12_IntentOrganisation  (starts at 00:54:09)

Section one point three states the intent of the study. Given the importance of uniform risk for bridges of the same category in a region, the primary intent is to develop a category-wise uniform risk-based earthquake-resistant design procedure for single-column reinforced concrete bridge piers.

The procedure aims to keep risk uniform across a country or region for a given bridge category, giving consistent structural performance according to category. And note how the two flavours relate. Risk-targeted design can be seen as a subset of uniform risk-based design. Owners still have flexibility in their risk levels, but only within the acceptable and target limits defined by the design Standards.

To estimate structural performance and the resulting risk, the procedure uses tri-directional nonlinear response history analysis, abbreviated Tri N R H A. Let me unpack each word.

Tri-directional: ground motion has three components, two horizontal and one vertical, and all three are applied to the model at the same time, as in a real earthquake. That matters for a bridge, because, as we saw, it has different vibration units and load paths in the three directions.

Nonlinear: the model follows the real backbone behaviour, cracking, yielding, softening, rather than a straight elastic line. The stiffness of the pier changes as damage grows, so the equation of motion has a k that is no longer a constant.

Response history: instead of a shortcut like a response spectrum, the equation of motion is solved step by step in time, a hundredth of a second at a time, through an entire recorded ground motion. You get the full history of the response: every displacement, every force, every cycle of damage.

It is the most realistic, and the most expensive, kind of analysis available. The thesis uses it for many piers and many ground motions, and that is what allows it to compute risk with confidence.

And the ultimate aim: to contribute to bridge category-wise uniform risk-based design guidelines, and to help create precomputed design charts and software tools that practising engineers can use directly. In other words, to take all of this research and make it usable in a design office.

Section one point four lays out the thesis. Chapter One, which you have just seen, introduces the broad idea and intent of the study, and the need for the research.

Chapter Two is a concise review of the literature. It identifies the gaps in current knowledge, and those gaps define the objectives and scope of the study.

Chapter Three proposes a method for identifying and quantifying structural damage in R C bridge piers, verifies it, and shows how to use it within a performance-based design framework.

Chapter Four elaborates the risk evaluation method in the context of Tri N R H A, with key insights about fragility analysis, and systematic ways to find the most efficient method of scaling ground motions and the most efficient intensity measure.

Chapter Five outlines the design procedure consistent with uniform risk-based criteria, develops efficient iteration strategies that minimise the number of design revisions, and ends with design recommendations for Indian bridges that can be applied directly in practice.

Chapter Six summarises the study, with key conclusions and recommendations.

And two annexes. Annex A describes, step by step, how single-column bridge piers are designed under the current Indian bridge design Standards. Annex B lists the design details of the bridge piers considered in the parametric study.

Let us recap Chapter One in eight sentences.

Of the eighteen loadings, the earthquake is the only non-stationary, random, dynamic, displacement loading.

Dynamic means inertia matters, and for an earthquake the equation of motion has an effective force equal to minus the mass times the ground acceleration.

Uncertainty is aleatory, which cannot be reduced, or epistemic, which can.

Designing to stay elastic is impractical, so we permit damage, without collapse.

A displacement loading lets a pier work past its peak strength; a force loading does not.

In single-column bridges, the pier is the only element allowed to be damaged.

Collapse can never be ruled out completely, so we quantify its probability: the risk.

And the goal of this thesis: a risk that is uniform within each bridge category, between an acceptable upper bound and a target lower bound.

Question 1. Why is foundation settlement a displacement effect, while wind is a force load? Pause the video and think about it.

Settlement imposes a movement and the force depends on restraint and stiffness; wind applies a pressure, a force, directly.

Question 2. A load rises over a time equal to five natural periods. Static or dynamic? Pause the video and think about it.

Essentially static: the ramp amplification factor is about one when the rise time is several natural periods.

Question 3. Ten years of data give a 'maximum' that is far too low. Aleatory or epistemic? Pause the video and think about it.

Epistemic: it comes from limited knowledge and shrinks with longer records.

Question 4. Why can a pier survive a displacement demand beyond its peak strength? Pause the video and think about it.

Because the earthquake imposes displacement; the pier only has to reach it without collapse, carrying whatever force its backbone gives.

Question 5. Why does a single-column bridge concentrate damage in the pier? Pause the video and think about it.

Deck damage gains nothing through bearings, bearing failure risks unseating, foundations are hard to repair.

Question 6. Why does uniform risk need a lower bound as well as an upper bound? Pause the video and think about it.

To keep risk uniform, and so predictable, within a category, and avoid spending resources unevenly.

That is the end of Chapter One. In the next video, Chapter Two, we review the literature: design approaches from force-based to risk-based, damage indices, fragility, hazard, and the gaps that this thesis sets out to fill. See you in the next lecture.
