# Bridge Pier Thesis Chapter 4 Evaluation of Risk: narration script


## C4S00_Opening  (starts at 00:00:00)

Welcome to Chapter Four! In Chapter Three we built a damage index that can say, for any earthquake, exactly which damage states a pier went through. Brilliant. But here's the uncomfortable question. Your pier is designed for one earthquake. What about the bigger one? The one nobody planned for?

Newmark and Rosenblueth, two giants of earthquake engineering, put it bluntly. The old idea was: design it so it never fails. Every load a fixed number. That works for a bookshelf. But with earthquakes, they said, that view is so naive it's sterile. Failure has a real chance of happening, and soon. So instead of pretending the chance is zero, let's measure it!

The thesis says it like this. A pier designed with the damage-allowed, no-collapse idea is fine for the earthquake it was designed for. But a future earthquake can be stronger, and then the pier might collapse. So the prudent thing is to estimate that probability of collapse, within the design life, and to see how our design choices push it up or down. That probability is what we call risk.

And to get it, this chapter runs a little tournament. Sixteen different ways to scale an earthquake record. One thousand nine hundred and twenty nonlinear analyses. And at the end, one winner. Keep a guess in your head: do you think the winner uses the vertical shaking, or ignores it? We'll find out.

Here's the road map. First, the big formula: risk is fragility combined with hazard. Then the hazard curve, which says how often each level of shaking comes. Then the longest part: choosing forty real earthquake records and scaling them, with sixteen candidate methods, and some statistics to judge them. Then the fragility curve, fitted by multiple stripes analysis and maximum likelihood. And finally a clever search for the best intensity measure. Ready? Let's go!

Before we start, here's what you'll be able to do by the end of this lecture. Six skills, and together they turn a pier and a map of shaking into one number: its risk of collapse.


## C4S01_RiskIntegral  (starts at 00:02:20)

Quick reminder from Chapter Two. Conditional risk asks: if this particular shaking happens, what's the chance of collapse? Absolute risk asks something bigger: over fifty years, at this location, with every possible earthquake that could come, what's the chance of collapse? The thesis picks absolute risk, because the goal is uniform risk: the same safety for a whole class of bridges across a region.

To combine the two pieces, we need one beautiful idea from probability: the total probability theorem. Let's warm up with a silly example. Will you get wet on your walk today?

Seventy percent chance of no rain, and then you stay dry. Twenty percent chance of drizzle, and then maybe a thirty percent chance you get wet. Ten percent chance of a storm, and then you're ninety percent soaked. Multiply each pair, add them up: fifteen percent. That's it. That's the theorem.

Now swap the words. Weather becomes earthquake intensity. Getting wet becomes reaching a damage state. And because intensity is a continuous number, the sum becomes an integral.

Here's Equation four point one. On the left: the probability of reaching damage state d s, within some period of time, for a bridge at location L. On the right, two ingredients.

In red, the fragility function: if shaking of intensity i m arrives, what's the chance of the damage state? That comes from the structure, from nonlinear analyses. In purple, the slope of the hazard curve: how likely is shaking right around i m, at this site? That comes from seismology, from probabilistic earthquake hazard assessment. The structure, times the earth. Integrate. Done!

Why the slope of the hazard, and not the hazard itself?

Because the hazard curve gives the chance of shaking above i m. To weight each intensity, we need the chance of shaking right in a thin slice around i m. That's the difference between two nearby points on the hazard curve, which is its slope. Each slice plays the role of one weather type in our umbrella example.

Let's watch it happen, with made-up but sensible numbers. In red, a fragility curve: a pier whose median collapse intensity is one and a half times the two-thousand-four-hundred-seventy-five-year shaking. In purple, the hazard curve for zone six, over fifty years. Small shaking: very likely. Big shaking: rare.

Now take the hazard's slope, the thin purple bump, which says where the likely shaking lives. Multiply it by the fragility, point by point. Where shaking is common, the pier is strong, so the product is tiny. Where the pier is weak, the shaking is rare, so again tiny. The product only lives in the overlap, in between. That yellow area, stretched taller here so you can see its shape, is the risk.

And here's the lever designers care about. Make the pier weaker, median one, and the risk jumps to about 3.7 percent. Make it stronger, median two, and it drops to about 0.27 percent. Small design changes, big changes in risk. That's why the thesis wants a reliable way to compute it.


## C4S02_Hazard  (starts at 00:05:58)

For a single bridge, the best hazard curve comes from a site-specific probabilistic hazard study. But that needs local faults, local soils, lots of work. Without it, a Standard-based curve is a fine stand-in. The thesis uses the draft Indian Standard's zone curves, which come from a rigorous country-wide study by Sreejaya, Raghukanth and colleagues.

Here's Equation four point two, the same one we met in Chapter Two. The chance that intensity exceeds i m, at a site in zone z i, within T D years. It's anchored at i m two four seven five, the shaking with a two-thousand-four-hundred-seventy-five-year return period. And k is a shape factor: point four two in zones two and three, point two six in zones four, five and six.

This chapter tests everything at three levels of shaking. What do those return periods actually mean? Let's turn them into chances over fifty years, using the Poisson formula: one minus e to the minus fifty over the return period.

Seventy three years: a fifty percent chance in fifty years. Basically, expect it. Nine hundred seventy five years: five percent. That's the design level, since this is an Important bridge in zone six. And four thousand nine hundred seventy five years: just one percent. Rare, but brutal.

And a quick sanity check. If intensity grows like the return period to the power k, then starting from point six g at nine seventy five years, the seventy-three-year shaking should be about point three one g, and the rare one about point nine two. The Standard's values are point three and point nine four. Close enough to smile about!

Here are both shapes, plotted against intensity as a fraction of the two-four-seven-five-year value. Both pass through two percent at one, by design. But look how differently they fall.

Why does the high-seismicity curve drop more steeply?

Because intensity grows like the return period to the power k. With a small k, a much rarer earthquake is only a bit stronger. In the active zones, strong shaking is fairly common, and the really rare one isn't that much stronger. Turn it around: going a little above the design intensity makes the chance drop fast. In the risk integral, that steepness decides where the weight sits.

Quick check with equation two point ten from last lecture. Which return period gives a five percent chance of being exceeded in fifty years?

About nine hundred and seventy-five years. One minus, one minus one over nine seven five, to the power fifty, is zero point zero five. Seventy-three years gives fifty percent, and four thousand nine hundred and seventy-five gives one percent.

Quick recap. Risk is the integral of fragility times the slope of the hazard. Absolute risk counts every possible earthquake, weighted by how often it comes. The hazard curve is anchored at the two-four-seven-five-year shaking with shape factor k. And our three test levels are fifty, five and one percent in fifty years.


## C4S03_StudyPier  (starts at 00:09:31)

Meet our test subject. A ten-metre single-column pier, two metres by two and a half, M thirty five concrete and Fe five hundred bars, one hundred and sixteen bars of thirty two millimetres. It carries seven thousand two hundred forty five kilonewtons. It's designed by the Indian codes as an Important bridge in zone six, the most active zone, so its design earthquake is the nine-hundred-seventy-five-year one. And these three numbers at the bottom, its natural periods, are going to matter a lot.

Each period is the classic spring-and-mass formula, two pi root of mass over stiffness. The mass is the seismic weight over g. The stiffness is a cantilever's, three E I over H cubed, using the cracked moment of inertia, three quarters of the gross one, from I R C S P one fourteen. And there's a small shear-deformation factor, alpha s, because a stocky pier also bends in shear. The concrete modulus comes from I R C one twelve.

Let's check them live. E c comes out at about 32.3 gigapascals. The mass is about seven hundred forty tonnes. With bending alone, I get 0.491 seconds along x and 0.392 along y. The shear term makes the pier a bit softer, and the thesis's final values are four eight eight and three nine eight thousandths. Vertically, the axial spring E A over H gives 0.042 seconds. The thesis says point zero four two. Lovely.

Why is the pier softer along x than along y?

Because when it sways along x, the section is only two metres deep, but along y it's two and a half. Stiffness grows with depth cubed, so the pier is almost twice as stiff along y. That's why x has the longer period. Remember this: later, x shows bigger drifts and more scatter.

Next the thesis pushes the pier statically in each direction, the uni-directional pushover from Chapter Three, until it collapses. The curves along x and y are symmetric about the origin, because the section and its bars are symmetric, which is normal for a pier with a central cap. The deformability, the displacement at collapse, is six hundred eighty six millimetres along x and four hundred ninety two along y. Vertically: four hundred thirty two in tension, but only forty six in compression!

Keep these numbers in your pocket. Later they become the deformability lines on the scatter plots. A drift that touches the line means the pier has collapsed.


## C4S04_GroundMotions  (starts at 00:12:18)

To shake our pier on the computer, we need real earthquake recordings. There are thousands of them. So which ones? The thesis uses two filters. First, magnitude and distance. Second, the shape of the record's spectrum should be compatible with the target spectrum, which we'll meet in a moment.

Magnitudes from six to eight, the range that does real damage to big structures. And two families by distance, following Brown and Saiidi: far-fault records from more than ten to fifteen kilometres away, and near-fault records from closer than that. Twenty of each.

Here they are, drawn from the real magnitudes and distances in Tables four point two and four point three. Distance runs up on a log scale. The blue dots are the far-fault records, from seventeen kilometres all the way out to two hundred and thirty nine, that's Bhuj two thousand and one, recorded in Ahmedabad. The red triangles are the near-fault records, from seven kilometres right down to a quarter of a kilometre. Takarazuka in the Kobe earthquake, and TCU zero six eight in Chi-Chi, were practically sitting on the fault!

And it's a who's who of famous earthquakes. Kobe, Chi-Chi, Bhuj, Sikkim, Nepal, and the Turkey-Syria earthquake of twenty twenty three. And three Indian earthquakes: Chamoli, Bhuj and Sikkim.

Near the fault, two special things can happen. Picture these three made-up sketches. A far-fault record is a jumble of wiggles. But near the fault, when the rupture runs towards you, the waves pile up, like a sonic boom for earthquakes. That's forward directivity, and it shows up as one big, long-period velocity pulse, across the fault, perpendicular to it.

The second feature is fling step. Along the direction of fault slip, the ground simply moves and stays moved. A permanent step in displacement. Whether you get one, the other or both depends on the fault mechanism: dip-slip or strike-slip.

Why check every near-fault record for these features?

Because distance alone doesn't guarantee anything. A record from closer than ten or fifteen kilometres might not have a pulse, and one from farther away might. So the thesis checks each near-fault record for these features explicitly, instead of trusting the distance.

The records come from four databases: PESMOS in India, CESMD, the Turkish TADAS archive, and the PEER NGA West two database.

Here's a subtle detail. Two of those databases apply a baseline correction that removes the fling step. Raw acceleration records drift when you integrate them twice, so the correction straightens the displacement, and the permanent step goes with it. So in this study, the near-fault records keep only the directivity pulses.

And the spread is huge. Far-fault peak ground accelerations go from four hundredths of a g to almost two and a half g. Near-fault vertical shaking reaches almost one point nine g, stronger than its horizontal maximum! Remember that when we ask whether the vertical component matters.


## C4S05_TargetSpectra  (starts at 00:15:43)

Before the target, a quick background. Imagine a row of little towers, each a mass on a stick, all with five percent damping, but different stiffness, so different natural periods. Short and stiff on the left, tall and floppy on the right. Shake the ground under all of them with the same record.

For each tower, write down the biggest acceleration it felt, and plot that against its period. That curve is the response spectrum, S A of T. At a period of zero, a perfectly rigid tower just moves with the ground, so S A of zero is the peak ground acceleration. A design code gives a smooth version of this curve: the target spectrum.

Here are the targets, from the draft Indian Standard, for zone six. Three levels: seventy three, nine seventy five and four thousand nine hundred seventy five years. Horizontal on the left, vertical on the right. For tri-directional analysis we need both.

The shapes are defined by corner periods. Horizontal: zero point zero one, zero point one, zero point four and six seconds. A ramp up, a flat plateau at two and a half times the peak ground acceleration, then a decay like one over T. The vertical spectrum is pinned closer to short periods: corners at zero point zero one, zero point one, zero point one five, zero point four and six seconds, and its peak ground acceleration is eighty percent of the horizontal one.

And here's why three levels. Each one pushes the pier into a different damage regime. Seventy three years, no to minor damage. The design level, minor to moderate. The rare one, moderate to extensive. A scaling method that's great at one level might be poor at another, so the thesis tests all three.

Now the pier's own periods. On the nine-hundred-seventy-five-year horizontal spectrum, put T one x, point four eight eight seconds, and T one y, point three nine eight seconds.

Do the same for all three return periods and all three directions, and we rebuild Table four point four. The printed values, and in brackets my recomputed ones. They agree to the third decimal, and the tiny gap along x is probably just T one x rounded to three digits.

Why is the y target bigger than the x target, when x is the weaker direction?

Because of where the two periods fall. T one y is point three nine eight seconds, just inside the plateau, which ends at point four. T one x is point four eight eight, just past the corner, on the decaying branch. So y gets the full one point five g, and x gets one point five times point four over point four eight eight, about one point two three. A softer structure attracts less acceleration. It still ends up with bigger drifts though, as we'll see.


## C4S06_ScalingMethods  (starts at 00:18:50)

A raw record is just whatever happened at that station. To ask how the pier behaves at the design level, we multiply each record by a scale factor, S F, so that its intensity matches the target. Now, here's the key choice in this thesis. Each record has three components: x, y and z. Do we scale them separately? No. One scale factor, for all three.

Why? Because the three components were produced together by one rupture. Their ratios are part of the physics. Scale them separately and you'd invent an earthquake that never happened. One factor keeps the record honest.

Three strategies decide what intensity measure we match. One: peak ground acceleration. Two: spectral acceleration at the fundamental period. Three: spectral acceleration over a whole range of periods, from T L to T U.

Three approaches decide how the components are combined: Minimum, Summation, and Average. Strategy two only gets the first two, which makes eight combinations.

And then each of the eight splits in two. Sub-approach a uses all three components to find the scale factor. Sub-approach b uses only the two horizontal ones, which is how most studies do it, but still applies the factor to the vertical. Eight times two: sixteen methods, with names like one A a or three C b. That b is our big question from the start: does the vertical belong in the scale factor?

Here they are, written for peak ground acceleration. Minimum: compute the target-to-record ratio for each component separately, and take the smallest. The component that's already strongest controls, because it has the most potential to damage the pier.

Summation: find the one factor that makes the squared misfits, x, y and z, add up to as little as possible. That's the method of least squares.

Average: the same, except the two horizontal components are averaged first, then compared with the target, as one residual. And the b versions just drop the z term.

And a quick background on least squares, because we'll use it a lot. We want the S F that minimises the sum of squared misfits. Take the derivative, set it to zero, and out pops a tidy formula: the sum of record times target, over the sum of record squared. No iteration needed.

Let's try it on a made-up record. Peak accelerations point four, point three and point two five g. Targets point six horizontal and point four eight vertical.

Minimum gives one point five, set by x, the strongest one. Summation gives 1.728 with z, 1.68 without. Average gives 1.784 and 1.714. Notice Minimum is always the gentlest, because it refuses to overshoot any component. The others accept overshooting the strong component to lift the weak ones.

Now some real numbers, from Table four point seven: far-fault records, scaled to the design level. A few rows and columns from the full sixteen.

Look at Whittier Narrows: scale factors from about nine to sixteen! It's a magnitude six record from forty one kilometres, quite gentle, so it has to be stretched a lot to look like the design earthquake. And Iwate goes the other way: point two to point six, because that record was already ferocious.

And look at Turkey Syria in the last row. With the a versions of methods two and three, it's scaled by about point three. With the b versions, by one to one and a half. Why such a jump? Because its vertical component is strong compared with the vertical target. When z is in the rule, z decides. Drop z from the rule, and the horizontals get a much bigger factor, and the vertical simply comes along for the ride.


## C4S07_PeriodRange  (starts at 00:23:08)

Matching at one period has a weakness. The moment the pier cracks and yields, it gets softer, and its period gets longer. So the earthquake it actually feels is spread over a range of periods. Strategy three matches the spectrum across a whole range, from T L to T U.

Here's how the thesis builds the ranges. Horizontally, the lower bound is the smaller of the two fundamental periods, point three nine eight seconds. The upper bound is the period of the pier when it's softened, using its secant stiffness: the force on the capacity curve at the expected displacement demand, divided by that displacement.

Vertically, the lower bound is T one z, and the upper bound is T one z times the square root of gross area over core area.

Here's the idea on a sketch of the capacity curve. The initial slope is the uncracked stiffness. But at the design earthquake, the pier is pushed out to some displacement demand. The thesis estimates that demand with the Target Displacement Method of Eurocode eight. Draw a line from the origin to that point: the secant stiffness. It's softer than the initial slope, so the period it gives is longer.

Background on that method. It turns the pushover curve into an equivalent single mass system with a bilinear curve, reads its displacement from the spectrum, with a correction for short periods, and converts it back. For our pier at the design level, Table four point twelve gives drifts of about one point zero five percent along x and point nine percent along y. Take the bigger one: about 105 millimetres.

Why is the vertical upper bound √(Ag/Ac) times T1z?

Because once the cover concrete spalls, only the confined core carries the axial load. The axial stiffness drops by core area over gross area, and since the period goes like one over the root of stiffness, it grows by the root of gross over core. With an example core of one point nine by two point four metres, that's about five percent longer.

Let's watch Method three C b work on an illustrative record. Green is the target. Blue is the record's spectrum, x and y averaged. The orange band is our period range.

Now we turn the dial. Too small, and the record sits under the target. Too big, and it sails over. Least squares finds the sweet spot, using only the periods inside the band: 2.72. Outside the band, we don't care how well it matches.


## C4S08_Statistics  (starts at 00:25:57)

Now the big experiment. Sixteen methods, times forty records, times three intensity levels. One thousand nine hundred and twenty tri-directional nonlinear analyses, with the model from Chapter Three.

For each analysis we record one number, the engineering demand parameter: the absolute maximum drift. Shear was checked in every run, and the shear demand never reached the capacity. And whenever the pier collapsed, the failure was the same story: concrete crushing, followed by bar buckling. Exactly the kind of thing our Chapter Three damage index was built to catch.

Twenty records give twenty drifts. How are they spread? Drift can't be negative, and a few records always push it a lot further than the rest. That's a skewed, long-tailed pattern, and it matches the lognormal distribution well: the logarithm of drift is normally distributed. The thesis found that too, like Dhakal and colleagues before.

Three summary numbers. The median: the exponential of the average logarithm. The dispersion, sigma: the standard deviation of the logarithms. And the eighty-fourth percentile: median times e to the sigma, one standard deviation up. For these twenty made-up dots: median 0.87 percent, sigma 0.35. Sigma is the star of this section: a small sigma means the scaling method gives consistent results.

Now the clever bit. How many records do we need to pin down the median? Equation four point twenty five gives the number n needed for the median to be within a confidence band of X percent. Flip it around, and with our twenty records, the confidence level is one hundred minus forty four point seven two one times sigma.

Where does it come from? The median of n samples wobbles by about sigma over root n, the standard error. Take two standard errors and you've got the usual confidence band. The narrower that band, the higher X.

Let's lay it out on a sigma scale. Below about point four five: high efficiency, more than eighty percent. Up to about point six seven: moderate. Up to about point nine: low. Beyond that, inefficient. And if sigma ever passes two point two three six, X drops below zero, meaning twenty records simply aren't sufficient. Efficiency only counts once sufficiency is met.

A real example from Table four point sixteen. Far-fault, seventy three years, method three C b, along x: sigma 0.4762. That gives 78.7 percent: moderate efficiency.

Let's try the efficiency formula. A method gives a scatter of zero point three in the log of the drift. How efficient is it?

One hundred minus forty-four point seven two one times zero point three. That's eighty-six point six percent. Above eighty, so it's highly efficient.

Let's recap the toolkit. Forty records, twenty far and twenty near. Targets from the draft Indian Standard at three levels. One scale factor per record, sixteen ways to choose it. And each method is judged by the scatter of the drift it produces. Next: the results. Which method wins?


## C4S09_Results  (starts at 00:29:39)

First result. The thesis compares the eighty-fourth percentile drift from the nonlinear analyses with the simple Target Displacement Method of Eurocode eight. Each bar spans the sixteen scaling methods, along x. The yellow tick is the simple method.

Look at that. The simple method underestimates the drift for all sixteen methods, and the gap gets worse as the shaking gets stronger. For near-fault, four-thousand-nine-hundred-seventy-five-year shaking, the worst method gives about 5 times the simple estimate. A static shortcut just can't see what three-directional shaking does to a yielding pier.

The thesis plots the log of drift for each direction, with three dashed lines: the logs of the deformabilities from Fig four point one. One point nine three along x, one point five nine along y, minus point seven seven vertically.

Why lines? Because once the pier collapses, its fibres have zero residual strength, and the analysis can't converge anymore. The drift would be meaningless. So the drift is capped at the line, and touching it simply means: collapsed. And the sufficiency check? Met by every method, in every scenario.

Now the scatter. Average the combined sigma of all sixteen methods, for each scenario. Watch it climb with intensity, in both families. Stronger shaking means more damage, more nonlinearity, and more ways for twenty records to disagree. That's conclusion one a: every method gets less efficient as the shaking gets stronger.

Two more patterns. At the design and rare levels, the vertical scatter beats both horizontals, because big axial deformation stacks on top of big sway. At seventy three years there's no fixed pattern. And x scatters more than y, the weaker direction we met earlier.

Here's every method's combined sigma, all ninety six of them, from the full Table four point seventeen. For far-fault records, the gap between the best and the worst method is about point three three, at every level. Stable. For near-fault records, it's point eight two, point seven one and point six two. So with near-fault shaking, picking the right method really matters. That's conclusion one b.

And now, our big question. Purple bars: the average sigma of the eight a methods, which use the vertical to set the factor. Green: the eight b methods, which don't. For far-fault records, it barely matters: the horizontals dominate the drift anyway. But for near-fault records, using the vertical makes the scatter worse, at all three levels.

Why would using the vertical make near-fault results scatter more?

The thesis's reason: near the fault, the vertical shaking is severe, and it contributes a lot to the maximum drift. My reading of the mechanism: when z sits in the rule, a strong vertical can set the factor by itself, and then x and y drift away from their target, differently for each record. More variety in, more scatter out.


## C4S10_Winner  (starts at 00:33:05)

To rank the methods, the thesis adds the three sigmas like the sides of a box: square, add, square root. A vector sum. For far-fault, seventy three years, method three C b, that gives 0.8328, exactly the printed value.

One subtlety. The combined sigma picks the winner, but confidence is quoted direction by direction. Why? A vector sum is always bigger than each of its parts, so it would make every direction look less reliable than it is.

Drum roll. Here are the winners, scenario by scenario. Far-fault at seventy three and nine seventy five years: three C b. Far-fault at four thousand nine hundred seventy five: one A a, plain old peak ground acceleration with Minimum. Near-fault at the two lower levels: three A b. And near-fault at the rare level: three C b again.

Notice something? Every single winner, except the rare far-fault case, is a b method. Remember the guess I asked you to keep at the start? The winner ignores the vertical when it sets the scale factor. One A a, the exception, is the one that keeps it.

Look direction by direction, and sometimes a different method is best for one component. For near-fault nine seventy five, along y, three C b edges out three A b. But by how much? One point six percent. The biggest such gap anywhere is thirteen percent, far-fault seventy three, vertical. So the overall winners are never far from the best in any direction.

Feed each winner's sigma into our confidence formula, and we rebuild Table four point sixteen. Every cell matches the printed table. Everything is efficient, except one: far-fault, rare level, vertical. Fifty seven percent. Inefficient.

Here's the full ranking, all sixteen methods, best at the top. Three C b is highlighted. First, first, tenth, second, second, first. Only once does it slip, in the far-fault rare case, and even there the whole far-fault field is packed within about point three of each other.

So, the recommendations. Three C b for far-fault, three A b for near-fault, up to the design level. At the rare level, three C b near, one A a far. They also work for one- and two-directional analysis, since fewer components only reduce the scatter. Don't use the vertical to find the scale factor. And if you want one method for everything, the champion is three C b: spectral acceleration over a range of periods, x and y averaged, vertical left out of the rule.


## C4S11_Fragility  (starts at 00:36:06)

We have the scaling method. Now the second half of the risk integral: the fragility curve. The plan: scale all forty records to six levels of shaking, from point one g to two point five g of peak ground acceleration. Forty times six, two hundred and forty analyses. For each one, Chapter Three's damage index gives a simple answer: did the pier collapse? Yes or no.

Here's how it looks with some made-up results. Each column is a stripe: forty records, all scaled to the same level. Red dots collapsed, grey dots survived. Weak shaking on the left: nearly everyone survives. Strong shaking on the right: nearly everyone collapses.

Equation four point twenty seven: at each stripe, the observed probability is just collapses over records, x j over n j. Six yellow points.

Now, which smooth curve explains those points best? The fragility is a lognormal curve with a median theta and a dispersion beta. For any guess of theta and beta, we can compute the chance of seeing exactly our counts at every stripe: that's the binomial probability, multiplied over the stripes. Maximum likelihood says: pick the theta and beta that make what we actually saw most likely.

Watch. I'll slide theta, with beta held at point four. The red curve moves, and on the right, the likelihood rises and falls. Too far left, and the curve says the pier is weak, but most records didn't break it. Too far right, the opposite. The peak is the best answer.

Now let both move together, and the computer finds theta 1.17 and beta 0.49. I generated this data with one point two and point four, and from just two hundred and forty yes-or-no answers, it landed close to them. Not bad!

One honest caveat. The beta here only captures record-to-record variability: how differently earthquakes of the same intensity treat the same pier. Uncertainty in materials and modelling is left out, on purpose, which keeps the study semi-probabilistic.


## C4S12_EfficientIM  (starts at 00:38:31)

Here's a puzzle. Method three C b scales the records over a range of periods. But a fragility curve needs one number on its horizontal axis. Spectral acceleration at which period? Pick badly, and the collapse points scatter all over, giving a huge beta. Pick well, and they line up neatly. A good intensity measure is one that makes beta small. So let's search for it.

The thesis lays out seven steps, demonstrated on a square pier with a fundamental period of point eight eight seconds. Choose the shaking levels. Scale with three C b. Run the analyses and flag collapse. Then the search: pick a trial period T m, read each scaled record's spectral acceleration there, fit the fragility, note its beta. Repeat for every trial period up to a cut-off. The winner is the period with the smallest beta.

Each record has two horizontal spectra, so the thesis combines them with a geometric mean: the square root of the product.

Why the geometric mean rather than the plain average?

Because the geometric mean is the average of the logarithms. Our fragility curve lives in log space, so averaging in log space is the natural match. And one very strong direction can't drag it up as much as it drags a plain average.

Here's what the search found for the demo pier. At a trial period of point one seconds, beta is a whopping one point two six six. The collapse points barely care what the spectral acceleration at point one seconds is. But slide along, and beta falls to a minimum of point two six one, at one point eight five seconds. Almost five times smaller!

And the two fragility curves, drawn from those printed medians and betas. The red one is a lazy slope: it barely tells you anything. The green one is crisp: below point three g almost nothing collapses, above half a g almost everything does. Same pier, same analyses. Only the yardstick changed.

Two more piers. A stiff, short-period one, point two two seconds: its best measure is period zero, which is just the peak ground acceleration, with a beta of point two eight. A long-period one, one point five seven seconds: best at three point one three seconds, beta point four eight. So for medium and long period piers, the best period sits around twice the fundamental period.

Why does the best period sit around 2 × T1?

Because by the time a pier collapses, it has cracked, yielded and lost much of its stiffness, so its effective period has stretched far beyond T one. The shaking that matters is the shaking at that stretched period. The thesis points out that the upper bound in method three C b is only about one point one times T one, which it calls a naive picture of the nonlinearity. So: use three C b to scale, but search separately for the efficient measure.

One last detail. Once you re-measure every scaled record at T eff, no two records share the same intensity anymore. Each point stands alone, so its observed probability is either zero or one. That's exactly the situation multiple stripes analysis with maximum likelihood was built for. And it's why the thesis uses many records, two hundred and forty, so that record-to-record variability isn't missed.


## C4S13_CutoffAndConclusions  (starts at 00:42:19)

How far should the search go? The thesis repeated it on seventy nine piers: fifteen designed ones, and sixty four from the parametric study in Chapter Five. Short-period piers give zero, meaning peak ground acceleration. A few deliberately poor designs give about four and a half. Everyone else lands between one and three times T one.

So the cut-off should be at least three times T one, and five times is recommended, so you never miss the true minimum. Across all the piers in the thesis, the longest period is one point five seven seconds. Three times that is four point seven one, so the thesis searches up to five seconds.

And how big is the best beta, usually? For most piers, between point one eight and point four, with an average of point two six. A few very deformable piers reach point six. And a handful sit at strange values, near zero, or point nine, or one point four. Those piers were so robust that they hardly ever collapsed.

Why would a pier that rarely collapses give a weird β?

Because maximum likelihood learns the steepness of the curve from the cases where some records collapse and some don't. If nearly every answer is no, there's almost nothing to learn the slope from, and beta can run off to almost anything.

Those piers aren't realistic designs anyway, so the thesis sets the acceptable range for single-column piers at point two to point four. For comparison, buildings typically come out at point three five to point four. A pier behaves like a single mass on a stick, simpler than a building, so a slightly smaller beta makes sense. And it's a good sign that the record selection and scaling did their job.

And one extra observation, about the eighty-fourth percentile spectra of the records. Near-fault motions carry much more energy at long periods, that's the directivity pulse at work. And their vertical spectra show how large near-fault vertical accelerations can be. Which is exactly why this thesis insists on tri-directional analysis.

Let's gather the conclusions. Every method gets less efficient as shaking grows. The method matters most for near-fault records. Three C b and three A b are the winners up to the design level, and the same methods work for one- and two-directional analysis. Leave the vertical out of the scale factor. If you only use one method, use three C b. For the intensity measure, peak ground acceleration for short piers, and spectral acceleration at two to three times the period for long ones. And a healthy beta for collapse sits between point two and point four.

Check your understanding. A pier that almost never collapses gives a fitted beta of zero point zero two. Would you trust that?

No. Maximum likelihood learns the slope from stripes where some records collapse and some don't. If almost every answer is no, there's nothing to pin it. For single-column piers, expect something between zero point two and zero point four.

And the whole chapter in four lines. Risk is hazard times fragility. Scale the records with three C b, leaving the vertical out of the factor. Measure shaking at the efficient period. And expect a beta between point two and point four. Now we have every tool we need. In Chapter Five, we put them to work: designing piers so that every one of them carries the same risk. That's the uniform risk idea, and it's where this thesis gets really exciting. See you there!
