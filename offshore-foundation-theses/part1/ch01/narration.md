# Narration script: PartI_Ch01_The_big_picture

Timestamps are positions in the joined video. These are the same words that appear as on-screen captions.


## S00_Intro  (0:00:00)

- `0:00:07` Welcome. This is the first lecture of Part One: Stephen Suryasentana's 2018 Oxford doctoral thesis on time-critical design methods for suction caisson foundations. The work was supervised by Byron Byrne, Harvey Burd and Avi Shonberg, and supported by a scholarship from Ørsted, which was called DONG Energy at the time.
- `0:00:30` Before we start, here is how this lecture works. The captions at the bottom are the narration. You can pause at any moment, and I recommend you do, especially at the derivations.
- `0:00:43` Whenever something happens, we will not just accept it. I will put up a card that asks: but why? or: but how? You get a few seconds to think, then the reasoning appears one step at a time. Try to answer before it does. That is where the real learning is.
- `0:01:04` Labels tell you who is speaking. Blue means the statement is from the thesis. Purple means standard textbook background that I add so you can follow, for example soil mechanics or finite elements.
- `0:01:17` Gold means a number worked out here from the thesis's own data, and orange means an illustration with made-up numbers, used only to show how a formula behaves.
- `0:01:29` And the four coloured boxes match the four boxes of the study guide: in plain words, why it works, worked example, and watch out.
- `0:01:43` Here is the whole thesis in one paragraph. A suction caisson is a steel upside-down bucket: a short, wide cylinder called the skirt, closed at the top by a lid. It is sunk into the seabed by pumping water out from under the lid, and it can be removed by pumping water back in.
- `0:02:05` Several caissons under a steel jacket frame can support an offshore wind turbine. A wind farm needs hundreds of such foundations, and choosing the best size for each one, and the best layout for the farm, means checking a very large number of candidate designs.
- `0:02:25` The most accurate tool for a single check is three-dimensional finite element analysis, 3DFE for short. But it is far too slow to run thousands of times. The fast traditional methods, meanwhile, are accurate only for the idealised soils and loads they were built for.
- `0:02:43` The thesis closes this gap with oxCaisson, a family of fast spring models, also called Winkler models, of a suction caisson. The caisson becomes a vertical line of thin rigid slices. Each slice is held by soil springs, and one more set of springs acts at the base.
- `0:03:02` The equations of the whole model are derived by the principle of virtual work, in Chapter 2. The springs are then tuned, step by step, so that the fast model reproduces slow 3DFE analyses of the same problem.
- `0:03:18` The result runs in seconds and gives nearly the same answers as 3DFE. So hundreds of offshore wind foundations can be designed and optimised quickly. That one sentence is the entire motivation of the thesis.
- `0:03:33` If a set of springs can reproduce 3DFE, why bother running 3DFE at all?
- `0:03:34` Pause here and think about it before the answer appears. If a set of springs can reproduce 3DFE, why bother running 3DFE at all?
- `0:03:51` First: springs are only the shape of a model. Their stiffness values are unknown until something tells you what they should be.
- `0:04:00` Second: 3DFE plays the role of the teacher. A few hundred slow analyses are run once, and the spring formulas are fitted so that they reproduce those analyses.
- `0:04:12` Third: after that one-off cost, the cheap model can be used millions of times, in design and in optimisation, where 3DFE would be hopeless.
- `0:04:22` So 3DFE is not replaced, it is distilled into springs. The thesis calls the result a surrogate model of 3DFE. We will come back to this word later in the lecture.
- `0:04:37` Each later model adds one layer of realism. First, oxCaisson-LE, for linear elastic soil. Then soil whose stiffness changes with depth, then a flexible skirt.
- `0:04:48` Then oxCaisson-NLE, for small-strain non-linear elastic soil. And finally oxCaisson-LEPP, for linear elastic, perfectly plastic soil, whose springs have yield surfaces.
- `0:04:57` On the right is why the family grows in this order. Every foundation must pass three checks, the limit states. They sit on different parts of the load versus displacement curve.
- `0:05:10` The fatigue limit state, FLS, lives on the first straight part: millions of small loads, where the soil is almost elastic and stiffness is what matters.
- `0:05:21` The serviceability limit state, SLS, lives where the curve bends: larger working loads, where displacement and tilt must stay within limits.
- `0:05:30` And the ultimate limit state, ULS, is where the curve flattens at the capacity: failure under the extreme storm.
- `0:05:38` A linear elastic model can only address FLS. A non-linear elastic model reaches SLS. Only an elasto-plastic model with yield surfaces can address ULS. So only the last member of the family, oxCaisson-LEPP, can check all three.
- `0:05:54` Why can a linear elastic model never check the ultimate limit state?
- `0:05:55` Pause here and think about it before the answer appears. Why can a linear elastic model never check the ultimate limit state?
- `0:06:11` A linear model says load = stiffness × displacement, for every load.
- `0:06:16` Double the load and the displacement simply doubles. The straight line never bends and never flattens.
- `0:06:23` But failure is exactly the point where the curve flattens: displacement grows with no extra load. A straight line contains no such point.
- `0:06:33` So a linear model has no idea of capacity. To know capacity you need a yield surface, which only the elasto-plastic LEPP model has.
- `0:06:47` Here is the reading map. Chapter 2 is the foundation for everything: every later model is just a choice of springs inside its framework. So Chapter 2 is the one to study most carefully.
- `0:07:01` From Chapter 3 two lines of development branch out. The elastic line runs from Chapter 3, homogeneous soil, to Chapter 4, stiffness varying with depth, and Chapter 5, the flexible skirt, and then to Chapter 6, the non-linear elastic springs.
- `0:07:17` The plastic line runs from Chapter 7, computing failure envelopes, to Chapter 8, fitting convex formulas to them, and Chapter 9, the yield surfaces of oxCaisson-LEPP.
- `0:07:28` Chapter 10 brings the two lines together in a design optimisation: oxCaisson-NLE does the serviceability check and oxCaisson-LEPP the ultimate check. Chapter 11 sums up, and the Appendix supports Chapters 4, 6, 9 and 10 with derivations.
- `0:07:46` Chapter 1 has no numbered equations. It explains the gap between slow accurate methods and fast rough ones, introduces oxCaisson, and sets up the vocabulary for the rest of the thesis.
- `0:07:58` First, what a suction caisson is and how it is installed.
- `0:08:04` Second, the three limit states that every foundation must pass.
- `0:08:08` Third, the three existing families of design method, and the weakness of each.
- `0:08:14` Fourth, the answer of the thesis: oxCaisson, calibrated against 3DFE.
- `0:08:19` Fifth, how the family is organised over Chapters 3 to 9.
- `0:08:24` And sixth, the limitations the author states honestly, plus the notation used everywhere after this.
- `0:08:31` Along the way I will add the background you need: a little wind-energy physics, effective stress and seepage, the idea of a yield surface, the basics of finite elements, and the beam on springs. Let us begin.

## S01_OffshoreWind  (0:08:47)


**Section 1 Why offshore wind?**

- `0:08:55` Wind power uses wind turbines to turn the energy of moving air into electricity. Turbines are normally grouped into wind farms, and a farm can be built on land, onshore, or at sea, offshore.
- `0:09:09` Onshore farms are cheaper to build and to maintain. Offshore farms have less visual impact, and the wind at sea is steadier and stronger, because there are no hills, trees or buildings to slow it down.
- `0:09:25` Why does 'stronger wind' matter so much? A little more wind cannot be worth that much... can it?
- `0:09:26` Pause here and think about it before the answer appears. Why does 'stronger wind' matter so much? A little more wind cannot be worth that much... can it?
- `0:09:44` Start from what power is: energy per second. The wind carries kinetic energy, and we want how much of it flows through the rotor area A each second.
- `0:09:56` The mass of air flowing through per second is density, rho, times area times speed. And each kilogram carries kinetic energy of v squared over two.
- `0:10:07` Multiply them: the power in the wind is one half rho A v cubed. Power grows with the cube of the wind speed. One v from the mass flow, v squared from the kinetic energy.
- `0:10:21` So ten percent more wind gives one point one cubed, which is one point three three: thirty three percent more power. That is why steady, strong offshore wind is so valuable.
- `0:10:37` This is the standard wind-power formula, background rather than thesis. The rotor can only capture a fraction C p of the power in the wind. Even an ideal rotor cannot exceed sixteen twenty-sevenths, about fifty-nine percent, the Betz limit, because the air must keep moving to leave the rotor.
- `0:10:59` Now the swept area. A equals pi D squared over four, so the area, and therefore the power, grows with the square of the rotor diameter.
- `0:11:10` Double the diameter, and four of the small discs fit inside the big one. Four times the power from one tower, one foundation and one installation.
- `0:11:25` Offshore wind became cheap quickly. In 2012 the UK government set a target to cut the cost of offshore wind power by a third, to one hundred pounds per megawatt hour by 2020.
- `0:11:39` By 2016, four years early, the average cost had already fallen to ninety-seven pounds per megawatt hour, according to ORE Catapult in 2017.
- `0:11:49` Let us check what that means. Down by a third to one hundred means the starting point was about one hundred and fifty, because two thirds of one fifty is one hundred.
- `0:12:02` And ninety-seven over one fifty is zero point six five. So the cost had fallen by about thirty five percent, a little more than the one-third target, four years ahead of schedule.
- `0:12:16` The fall in cost came mainly from economies of scale: bigger turbines and larger projects. Fewer, bigger turbines produce the same power, so there are fewer foundations to install and fewer machines to maintain for the same energy output.
- `0:12:34` There is a catch. A bigger rotor on a taller tower also pushes harder, with a longer lever arm. The wind pushes on the rotor with a force called the thrust, T.
- `0:12:48` At the seabed, that thrust acting at height h above it gives an overturning moment, M equals T times h. The foundation has to resist this moment.
- `0:12:59` Thrust is also proportional to the swept area, so to D squared. The hub must sit higher to clear the waves with longer blades, so h grows with D too. Put together, the moment grows roughly with D cubed. Power grows with D squared, but the moment grows faster.
- `0:13:20` To feel the size, take a modern fifteen megawatt class rotor, about two hundred and twenty metres across, at about eleven metres per second, with a thrust coefficient of about zero point eight. The swept area is about thirty-eight thousand square metres.
- `0:13:37` The thrust is then about two point three meganewtons. Acting about one hundred and fifty metres above the seabed, that is an overturning moment of around three hundred and forty meganewton metres, before we even add the waves. That is what the foundation must carry.

## S02_Foundations  (0:13:57)


**Section 2 How do you hold a turbine up at sea?**

- `0:14:04` Most offshore wind turbines stand on monopiles, according to WindEurope in 2017. A monopile is a single large-diameter steel tube, driven, that is hammered, or drilled into the seabed. It carries the loads into the soil.
- `0:14:18` A monopile resists the whole overturning moment by bending, and by pushing sideways on the soil along its embedded length.
- `0:14:27` As turbines grow, and as water gets deeper, more than about forty metres, monopiles become uneconomically large.
- `0:14:35` Why does deep water make a monopile disproportionately bigger?
- `0:14:37` Pause here and think about it before the answer appears. Why does deep water make a monopile disproportionately bigger?
- `0:14:51` First, in deeper water the wind and wave loads act higher above the seabed. A longer lever arm means a bigger moment where the pile enters the soil.
- `0:15:03` Second, the pile itself becomes a longer cantilever standing in the water. More free length to bend means it needs more bending stiffness to keep the tower from swaying too much.
- `0:15:15` Third, a thin-walled tube resists bending through its second moment of area, roughly pi D cubed t over eight. To stay stiff enough, the diameter and the wall thickness must grow.
- `0:15:28` And everything grows with them: steel mass, hammer size, vessel size, noise. At some point a frame standing on several smaller feet becomes cheaper. That is the jacket.
- `0:15:45` The alternative studied in this thesis is a multi-legged steel frame, a jacket, standing on suction caissons. This is thesis Figure 1.1.
- `0:15:54` Ørsted, then called DONG Energy, installed the first suction bucket jacket for offshore wind in 2014, at the Borkum Riffgrund 1 wind farm, thesis Figure 1.2. It was a three-legged jacket on suction caissons.
- `0:16:08` The oil and gas industry had used suction caissons for many years, mainly to anchor offshore structures, for example Bye and others in 1995, Byrne and Houlsby in 2003, and Houlsby, Ibsen and Byrne in 2005. But this was a first for offshore wind.
- `0:16:27` Now, why can several small feet beat one big pile? Watch what the frame does with the wind thrust.
- `0:16:37` The jacket turns most of the overturning moment into a push-pull pair of vertical loads on its feet. The downwind leg is pushed down, the upwind leg is pulled up. A wide frame has a long lever arm between its feet, so the vertical forces needed are modest.
- `0:16:57` With two legs a distance s apart, the moment is balanced by a couple: M is about delta V times s, so delta V is about M over s. The wider the frame, the smaller the push and pull.
- `0:17:13` With our illustrative three hundred and forty meganewton metres and legs thirty metres apart, each foot sees roughly eleven meganewtons of push or pull: large, but a vertical load, which a wide caisson carries efficiently.
- `0:17:28` If the jacket turns the moment into push and pull, why does the thesis insist every caisson is analysed for all six load components (6DoF)?
- `0:17:29` Pause here and think about it before the answer appears. If the jacket turns the moment into push and pull, why does the thesis insist every caisson is analysed for all six load components (6DoF)?
- `0:17:50` The horizontal thrust must still reach the seabed: it is shared as horizontal forces on the feet.
- `0:17:57` Wind and waves come from any direction, and are often misaligned, so the horizontal forces and moments have two components each.
- `0:18:06` A real frame is not infinitely stiff, so some moment still arrives at each foot; misaligned loads and yaw also twist the structure, giving torque.
- `0:18:17` So each caisson sees V, two H's, two M's and a torque T: six degrees of freedom.
- `0:18:28` Other foundation options exist. Gravity-based foundations are heavy bases that rely on their own weight. Piled jackets are jackets pinned to the seabed by piles. And floating foundations are moored rather than fixed.
- `0:18:41` Which one is chosen depends on many factors, such as water depth, soil conditions and turbine size. This thesis is about the caisson feet of the fourth option.

## S03_Caisson  (0:18:55)


**Section 3 What a suction caisson is, and how it goes in**

- `0:19:01` A suction caisson is also called a suction bucket, a bucket foundation or a skirted foundation. It is a circular steel upside-down bucket. The thin cylindrical wall is the skirt, and the top plate is the lid.
- `0:19:16` Two numbers describe its size: the diameter D and the skirt length L. Suction caissons are short and wide: L over D is typically below about one, very different from a slender pile.
- `0:19:32` Its key advantage over a monopile is the way it is installed, thesis Figure 1.3. Step one: it first sinks partway into the seabed under its own weight.
- `0:19:45` Now the skirt tip has cut into the soil and sealed itself. The water inside the bucket, between the lid and the soil plug, is trapped. It cannot escape around the tip.
- `0:19:59` Step two: pumps remove the water trapped under the lid. The pressure inside drops below the pressure outside, and this pressure difference pushes the caisson the rest of the way down.
- `0:20:18` Why does pumping water OUT push the bucket DOWN? Nothing is pushing on it from above...
- `0:20:19` Pause here and think about it before the answer appears. Why does pumping water OUT push the bucket DOWN? Nothing is pushing on it from above...
- `0:20:36` Something is pushing from above: the sea itself. Water pressure at depth h is the unit weight of water times h, roughly ten kilopascals for every metre of water.
- `0:20:48` Before pumping, that same pressure acts on the top of the lid and, through the trapped water, on its underside. The two forces cancel.
- `0:20:59` Pumping some water out lowers the pressure under the lid by an amount we call the suction, s. The water above the lid is still at full pressure.
- `0:21:10` So the lid feels a net downward force: the suction times the lid area, s times pi D squared over four. In effect, the caisson is pressed into the ground by the weight of the sea above it, without any hammer.
- `0:21:31` Here is the lid as a free body. Before pumping, the outside pressure on top, gamma w h, equals the inside pressure underneath. Net force: zero.
- `0:21:42` After pumping, the inside pressure is lower by the suction s. The arrows underneath shrink. The difference, s, acts on the whole lid area.
- `0:21:53` Let us put in numbers. Take a caisson eight metres in diameter and a suction of one hundred kilopascals. The lid area is pi times eight squared over four: fifty point three square metres.
- `0:22:07` The extra downward force is one hundred times fifty point three, about five thousand and thirty kilonewtons. That is about the weight of five hundred and ten tonnes, and it comes from a pump, not from ballast or a pile hammer.
- `0:22:25` Is there a limit to how much suction you can apply?
- `0:22:26` Pause here and think about it before the answer appears. Is there a limit to how much suction you can apply?
- `0:22:41` Yes. In sand, the suction drives water to flow up through the soil plug. Too strong a flow makes the sand lose all its strength and boil: a failure called piping. This is background, not thesis.
- `0:22:56` In any soil, too much suction can also lift the plug up inside the bucket, called plug heave, instead of pushing the skirt down.
- `0:23:06` And the absolute pressure under the lid can never fall below zero: the water would start to boil, or cavitate. In shallow water, this puts a ceiling on the available suction.
- `0:23:19` So suction is applied with care, and its limits are design checks of their own. Next, let us see exactly why water flowing upward weakens sand.
- `0:23:34` Step three, in sand: the suction also drives water to seep up through the soil inside the caisson: down outside the skirt, round the tip, and up through the plug.
- `0:23:47` This seepage lowers the resistance at the skirt tip and along the inner skirt wall, which helps installation: Houlsby and Byrne, 2005.
- `0:23:59` Step four: pumping water back in reverses the process. Overpressure under the lid pushes the caisson out. So removing, or decommissioning, the caisson at the end of its life is easy, which is a real environmental and cost advantage.

## S04_EffectiveStress  (0:24:18)


**Section 4 Background: why upward seepage weakens sand**

- `0:24:27` Soil is a skeleton of solid grains with water in the pores between them. When a load acts on the soil, part of it is carried by the grains pressing on each other at their contacts, and part by the pressure of the pore water.
- `0:24:47` Terzaghi's principle: the effective stress, sigma prime, is the total stress minus the pore water pressure. The effective stress is the part carried through the grain contacts.
- `0:24:58` And here is the crucial fact: the strength and stiffness of soil depend on the effective stress, not on the total stress. Friction between grains needs grains pressed together. Water pressure presses equally on all sides of a grain, so it does not press grains against each other.
- `0:25:19` For example, the friction that sand can develop on a steel wall is the effective normal stress times tan delta, where delta is the interface friction angle. Halve sigma prime and you halve the friction.
- `0:25:36` Under still water, the effective stress grows with depth. Each metre of soil adds its buoyant unit weight, gamma prime, which is the saturated unit weight minus the unit weight of water, because the water buoys the grains up.
- `0:25:52` For a typical sand, gamma sat is about twenty, so gamma prime is about ten point two kilonewtons per cubic metre. At five metres depth, sigma prime v is about fifty-one kilopascals.
- `0:26:05` Now let water flow upward through the soil, with a hydraulic gradient i: the loss of water head per metre of flow path. The effective stress becomes gamma prime minus i gamma w, times z.
- `0:26:19` Watch the line as the gradient increases. At i equals zero point five, the effective stress is roughly halved. The grains press on each other less and less.
- `0:26:31` And at i of about one point zero four, it reaches zero. The grains are no longer pressed together at all.
- `0:26:41` Why exactly does UPWARD flow reduce the effective stress?
- `0:26:42` Pause here and think about it before the answer appears. Why exactly does UPWARD flow reduce the effective stress?
- `0:26:57` Flowing water loses energy, called head, as it squeezes through the narrow pores. That lost energy is not destroyed. It goes into dragging the grains along with the flow.
- `0:27:09` The drag per unit volume of soil is called the seepage force, j, equal to i times gamma w, and it acts in the direction of flow.
- `0:27:20` Upward flow drags the grains up, against their own buoyant weight gamma prime. So the net downward push per unit volume becomes gamma prime minus i gamma w.
- `0:27:32` Less net weight pressing down means smaller contact forces between grains. So the effective stress falls, and with it the friction on the skirt, sigma prime tan delta, and the bearing resistance at the tip. Exactly what makes the caisson easier to push in.
- `0:27:53` Here the gold arrows are the contact forces passing down through the grain skeleton: the effective stress made visible.
- `0:28:01` Now turn on an upward flow. The seepage force lifts the grains, and the contact forces shrink.
- `0:28:09` When the gradient reaches the critical value, i c equals gamma prime over gamma w, about one for most sands, the effective stress is zero.
- `0:28:22` With zero effective stress the sand has no strength at all. It behaves like a heavy liquid, it boils. Inside a caisson this is piping, and it can stop installation. So the suction in sand is raised only as far as is safe.
- `0:28:40` Numbers make it concrete. With gamma prime of ten point two, i c is one point zero four. At three metres depth, a gradient of zero point five gives about sixteen kilopascals instead of thirty-one: the inner skirt friction is roughly halved.
- `0:28:58` Back to the thesis. Its point is simply this: in sand, suction helps installation twice, once by pushing, and once by weakening the soil it must push through. Notice, though, that the thesis itself only studies the caisson after installation, wished in place, and only in clay-like soil. We will come back to that in the limitations.

## S05_WhyCaissons  (0:29:22)


**Section 5 Why suction caissons suit offshore wind**

- `0:29:28` Why do suction caissons suit offshore wind? The thesis gives four reasons. First: turbines keep getting larger, and as we saw, this pushes monopiles towards uneconomic sizes.
- `0:29:39` Second: as wind farms move into deeper water, installing monopiles can cost more than installing caissons, because the monopile must grow with both the turbine and the water depth.
- `0:29:51` Third: a caisson-based foundation can be deployed and installed within a few hours, in a single operation, with cheaper equipment. A monopile needs several operations that can take days, and weather delays can make this worse, as Byrne and others noted in 2000.
- `0:30:09` Fourth: installation is quiet. Some countries, such as Germany, limit the underwater noise allowed during installation, to protect marine mammals. Pile driving needs expensive, specialised noise-reduction equipment, which may make monopiles less economical, while suction installation stays below the limits.
- `0:30:27` Why does 'a few hours in one operation' matter so much offshore?
- `0:30:28` Pause here and think about it before the answer appears. Why does 'a few hours in one operation' matter so much offshore?
- `0:30:43` Offshore work needs weather windows: periods of calm sea when the vessel can safely work.
- `0:30:50` An installation vessel costs a great deal per day, whether it is working or waiting.
- `0:30:57` A job that fits inside one short window avoids waiting days for the next one.
- `0:31:04` Hammering a pile takes several stages; any of them can be stopped by weather. Fewer, shorter steps = less exposure to delay.

## S06_TheProblem  (0:31:15)


**Section 6 The problem the thesis tackles**

- `0:31:21` Existing design methods for suction caissons are either accurate but slow, or fast but accurate only for limited ground profiles and load cases.
- `0:31:31` A fast method can be accurate, but only in a small region close to the cases it was built for. Step outside that region, and its accuracy drops.
- `0:31:43` What a wind farm needs is the top-right corner: fast and accurate, for most real ground conditions. Nothing sat there before this thesis.
- `0:31:52` For oil and gas this did not matter. Caissons there are used for a few one-off structures, and a slow but accurate method is good enough.
- `0:32:03` A wind farm is a large-scale design problem with hundreds of foundations. So computational efficiency becomes a core requirement.
- `0:32:13` Optimising a farm means choosing foundation sizes, layout and so on, which needs many iterations. The set of all feasible designs is called the candidate space. Here each square is one design, a combination of diameter and skirt length, coloured by its true cost.
- `0:32:31` For a real project the candidate space can be huge: every foundation location, every size, every layout. If each design check is slow, searching it for the best design takes impractically long.
- `0:32:44` So engineers first cut the candidate space down, using judgement, for example considering only a few sizes, or fast but rough methods, to a smaller set of potentially optimal designs: the shortlisted space.
- `0:32:58` Only the shortlist is then checked with accurate but slow methods such as 3DFE.
- `0:33:04` But suppose the rough step was wrong, and the true optimum lay outside the shortlist. Then 3DFE never even sees it. The final design is sub-optimal, and the saving a better design would have brought is lost.
- `0:33:19` Here is the same idea in one dimension, the spirit of thesis Figure 1.4. In green, the true cost of each design; in red, a rough method's estimate. The rough curve has its minimum in the wrong place.
- `0:33:35` The shortlist sits around the rough minimum. Checking it with 3DFE finds the best design inside it, in blue. The true optimum, in gold, is elsewhere.
- `0:33:46` The difference in cost between the two is the lost opportunity cost. The research is therefore motivated by the need for design methods that are both fast and accurate.
- `0:33:59` The final check was done with 3DFE, the most accurate method. So why can the final design still be sub-optimal?
- `0:34:00` Pause here and think about it before the answer appears. The final check was done with 3DFE, the most accurate method. So why can the final design still be sub-optimal?
- `0:34:19` 3DFE only checks the designs you hand it. It does not search.
- `0:34:24` The search was done by the rough method, when the shortlist was chosen.
- `0:34:30` An accurate check of the wrong candidates gives an accurate answer to the wrong question.
- `0:34:37` So the accuracy that matters is the accuracy during the search. That needs a method fast enough to use for the whole search, and accurate as well.
- `0:34:51` Let us feel the numbers with an illustration. Suppose a farm has one hundred foundation locations, and the engineer wants to compare one thousand combinations of diameter and skirt length at each. That is one hundred thousand analyses.
- `0:35:06` At ten hours per 3DFE analysis, that is a million hours. Divide by eight thousand seven hundred and sixty-six hours in a year: about one hundred and fourteen years of computer time.
- `0:35:20` At one second per analysis it is one hundred thousand seconds: about twenty-eight hours. Overnight, more or less. A fast method lets the whole candidate space be searched, instead of a rough shortlist.
- `0:35:35` A note on words, and it matters. In this thesis, accuracy means how correctly a method solves its own assumed, usually simplified, model of the problem. It does not mean how well the answer matches reality.
- `0:35:50` Engineers have two words for this. Verification asks: is the model solved right? Validation asks: is it the right model of reality? oxCaisson is judged on the step from idealised 3DFE to springs, the verification step.
- `0:36:05` Whether the idealised soil model represents a real seabed is a separate question, which the thesis does not claim to answer. Keep this in mind whenever you read that oxCaisson matches 3DFE within a few percent.

## S07_OxCaisson  (0:36:20)


**Section 7 The proposed solution: oxCaisson**

- `0:36:27` oxCaisson is a family of computationally efficient design methods for suction caissons.
- `0:36:32` They are meant for time-critical applications, such as large-scale foundation design optimisation. That is why the thesis calls them time-critical design methods.
- `0:36:42` Unlike existing fast methods, they work for most ground conditions of practical importance.
- `0:36:48` They also handle the complete six-degrees-of-freedom loading.
- `0:36:51` And each method is calibrated against the results of 3DFE analyses. This makes oxCaisson a surrogate model of 3DFE.
- `0:37:02` A surrogate model is a cheap model trained to imitate the input-output behaviour of an expensive one. Here the expensive model is 3DFE. Each red point is one slow 3DFE run: hours each.
- `0:37:16` The cheap model, in green, is built so that it passes through those runs. Once it exists, it can be evaluated anywhere, in milliseconds.
- `0:37:28` One important point of interpretation. oxCaisson is not a blind curve fit like this green line. Its structure is mechanics: slices, springs and virtual work. Only the spring stiffnesses are calibrated.
- `0:37:41` That built-in mechanics is what lets it be reused for new soil profiles and flexible skirts, where a pure fit would have nothing to say. Hold on to this; it is exactly the weakness of macro-element models that we meet later.
- `0:38:00` oxCaisson works for homogeneous soil, uniform stiffness everywhere. That is the toy problem of Chapter 3.
- `0:38:07` For non-homogeneous soil, whose stiffness, G, changes with depth: typical of seabed clays that get stiffer as they are buried deeper. That is Chapter 4.
- `0:38:17` And for multi-layered soil, with distinct layers of different stiffness, also handled by the method of Chapter 4. Remember this one: it is the case where an existing macro-element model failed.
- `0:38:34` Six degrees of freedom means freedom to move in three-dimensional space in six independent ways: three translations and three rotations. Each one has its own load.
- `0:38:45` Two horizontal forces, H x and H y.
- `0:38:49` A vertical force, V, which the thesis takes as positive downwards.
- `0:38:54` Two overturning moments, M x and M y, which try to rock the caisson about the horizontal axes.
- `0:39:02` And a torque, Q, which tries to twist it about the vertical axis.
- `0:39:08` The thesis collects them in a load vector P, and the matching displacements in a vector S: two horizontal displacements, a vertical one, two rotations and a twist. Each load pairs with its own displacement. Chapter 2 builds on this pairing.
- `0:39:28` How much faster? These are forward pointers to later chapters. In Chapter 3, 3DFE took thirty-six hours to run the one hundred and forty-four analyses needed for the global stiffness results. oxCaisson-LE took less than a second in total.
- `0:39:44` Chapter 6 reports five hours of 3DFE against two seconds for oxCaisson-NLE.
- `0:39:49` And Chapter 9 reports one point seven hours of 3DFE against fourteen seconds for oxCaisson-LEPP.
- `0:39:56` Work out the speed-ups. More than one hundred and thirty thousand times for the linear elastic case. Nine thousand times for the non-linear elastic case. And one point seven hours is six thousand one hundred and twenty seconds, divided by fourteen: about four hundred and forty times for the elasto-plastic case, which matches the thesis's figure.
- `0:40:20` Why is a chain of springs so much faster than 3DFE?
- `0:40:22` Pause here and think about it before the answer appears. Why is a chain of springs so much faster than 3DFE?
- `0:40:37` Count the unknowns. A 3DFE mesh of a caisson in soil can have hundreds of thousands of nodal displacements, all solved together.
- `0:40:46` oxCaisson has a few dozen slices with six unknowns each: hundreds of unknowns, not hundreds of thousands.
- `0:40:54` The work to solve a system grows faster than linearly with its size, so 1000 times fewer unknowns can mean far more than 1000 times less work.
- `0:41:05` Non-linear problems repeat that solve many times (iterations, load steps). Every saving is multiplied. We will see the finite element machinery properly in Section 13.

## S08_LimitStates  (0:41:17)


**Section 8 Limit states: the three checks every foundation must pass**

- `0:41:23` Definition 1.1. A limit state is a condition beyond which a structure, or part of it, exceeds a specified design requirement. Think of it as a line you must not cross.
- `0:41:36` After installation, the design of a foundation must satisfy three key limit states: fatigue, serviceability and ultimate.
- `0:41:44` Here is the thesis's Section 1.2 as a table, with an added column giving the typical design question.
- `0:41:51` The fatigue limit state checks damage that builds up from repeated loads. The loads are small, so the behaviour is close to linear elastic. The question is: is the foundation stiffness right, and does repeated loading stay harmless?
- `0:42:07` The serviceability limit state checks that displacement or deformation stays within what normal use allows. Loads go past the linear range, and the curve starts to bend. Will the turbine tilt or settle more than allowed?
- `0:42:22` The ultimate limit state checks that the foundation can carry the load without failing. The load reaches its ultimate capacity, and displacements become excessive. Can it survive the extreme storm?
- `0:42:37` Thesis Figure 1.5 draws all three limit states on one idealised load-displacement curve. Watch the load rise. At first the curve is straight: the FLS region.
- `0:42:49` Under FLS, the applied loads are at the low end of the range the foundation will meet in its life, so the behaviour is approximately linear elastic.
- `0:43:00` Then the curve bends over: the SLS region. The loads go beyond the linear elastic range and the response becomes non-linear. Notice the curve falling away from the dashed straight line.
- `0:43:14` Finally the curve flattens at the capacity: the ULS region. The foundation reaches its ultimate load capacity, and the displacements become excessive.
- `0:43:25` Each limit state needs a different kind of model. The fatigue check mainly needs the small-strain, linear elastic foundation stiffness. The serviceability check needs the curved part. The ultimate check needs a model that knows when the soil fails under combined loads.
- `0:43:42` A linear spring cannot answer the last two questions. And a pure capacity calculation cannot answer the first two. That is the whole logic behind the oxCaisson family.
- `0:43:55` A turbine on its tower and foundation behaves, roughly, like a mass on a spring. Pull it and let go, and it vibrates at its natural frequency: f n equals one over two pi, times the square root of k over m.
- `0:44:16` Here k is the stiffness of the whole system, and the foundation's stiffness is part of it. A softer foundation means a lower natural frequency. A stiffer one, a higher frequency.
- `0:44:29` Why does that matter? A turbine is shaken at particular frequencies. 1P is the rotor's rotation frequency, and 3P is the blade-passing frequency, three blades passing the tower per turn. For a large turbine turning at roughly five to ten revolutions per minute, these are bands like those shown, as an illustration.
- `0:44:51` Designers usually aim the natural frequency into the narrow gap between 1P and 3P, the soft-stiff design. If they get the foundation stiffness wrong, f n can drift into a red band.
- `0:45:07` Why would a frequency in the red band be so damaging, if each load is small?
- `0:45:09` Pause here and think about it before the answer appears. Why would a frequency in the red band be so damaging, if each load is small?
- `0:45:26` Near resonance, every small push arrives in step with the motion, so the response is amplified many times.
- `0:45:34` Bigger stress cycles in the tower and welds, repeated millions of times, add up to fatigue damage.
- `0:45:41` Fatigue damage is counted with Miner's rule: D = Σ nᵢ / Nᵢ, cycles applied over cycles to failure at each stress level; failure when D reaches 1.
- `0:45:53` So the FLS check is really a stiffness check. That is why even the simplest member, oxCaisson-LE, is useful: it gets the small-strain stiffness right.
- `0:46:09` Serviceability is about how far the foundation moves under working loads. For a turbine, the critical number is usually the permanent tilt, which must stay within a small limit, a fraction of a degree, set by the turbine maker. Settlement matters too.
- `0:46:26` The ultimate limit state is about failure in the extreme storm. And here is a subtle point: under combined loads, capacity is not one number. How much vertical load the caisson can take depends on how much moment and horizontal load act at the same time.
- `0:46:45` The set of all combinations at which it fails forms a failure envelope, also called a yield surface. Building those surfaces is the job of Chapters 7, 8 and 9.

## S09_Hyperbola  (0:46:58)


**Section 9 Worked example: one curve, three regions**

- `0:47:04` The guide adds a worked example, with made-up numbers, to show the three regions in one formula. Let load F and displacement u follow this hyperbola, with initial stiffness K and capacity F u.
- `0:47:19` Why does this formula have exactly the shape we want: straight at first, flat at the end?
- `0:47:21` Pause here and think about it before the answer appears. Why does this formula have exactly the shape we want: straight at first, flat at the end?
- `0:47:38` When u is small, Ku/Fu ≪ 1, the denominator ≈ 1, so F ≈ K·u: a straight line of slope K.
- `0:47:47` When u is large, Ku/Fu ≫ 1, the 1 is negligible, so F ≈ Ku / (Ku/Fu) = Fu: flat at the capacity.
- `0:47:57` In between, the denominator grows smoothly, so the curve bends smoothly from one to the other.
- `0:48:04` One formula, two parameters, three regions. It is a very common soil model (Kondner's hyperbola).
- `0:48:13` Let us derive the secant stiffness, load divided by displacement. First, multiply both sides by the denominator.
- `0:48:21` Expand the bracket: F plus F over F u, times K u, equals K u.
- `0:48:27` Now F over F u is just the fraction of capacity being used. Call it f. Move that term to the right: F equals K u minus f K u.
- `0:48:40` Factor out K u: F equals K u times one minus f.
- `0:48:45` Divide by u. The secant stiffness, F over u, equals K times one minus f. A beautifully simple result.
- `0:48:54` Now read off values. At ten percent of capacity, the secant stiffness is still zero point nine K: nearly linear, the FLS region. At fifty percent it is half of K: clearly non-linear, SLS. At ninety percent it is only a tenth of K.
- `0:49:14` The gold line is the secant from the origin to the current point. Its slope is the secant stiffness. Watch it swing down as the load approaches capacity.
- `0:49:30` Now the displacements. From F over u equals K times one minus f, u equals F u over K, times f over one minus f.
- `0:49:41` At ten percent of capacity, u is zero point one one F u over K. At ninety percent, it is nine F u over K. Nine times the load gives about eighty-one times the displacement.
- `0:49:56` Why 81, and not 9?
- `0:49:57` Pause here and think about it before the answer appears. Why 81, and not 9?
- `0:50:10` u = (Fu/K)·f/(1−f) has two parts: the load fraction f, and the softening factor 1/(1−f).
- `0:50:16` Going from f = 0.1 to f = 0.9 multiplies f by 9.
- `0:50:22` It also multiplies 1/(1−f) from 1/0.9 ≈ 1.11 to 1/0.1 = 10, another factor of 9.
- `0:50:30` 9 × 9 = 81. The soil carries more load and gets softer at the same time. This is the 'excessive displacement' that marks ULS.
- `0:50:43` One more step that you will need later, worked here. The tangent stiffness is the slope of the curve at the current point, d F by d u. The quotient rule gives K over one plus K u over F u, all squared.
- `0:51:00` And from our previous result, one plus K u over F u is one over one minus f. So the tangent stiffness is K times one minus f, squared.
- `0:51:12` The tangent always falls faster than the secant. At ninety percent of capacity, the next bit of load meets only one percent of the initial stiffness. Chapter 6 uses exactly these two ideas, secant and tangent stiffness, for oxCaisson-NLE.
- `0:51:31` Many design methods exist for each limit state, differing in complexity, accuracy and efficiency. The thesis reviews only methods that can assess all three limit states. So it leaves out methods such as limit analysis, which can only assess ULS: for example Aubeny and others in 2003, and Aubeny and Murff in 2005.
- `0:51:55` Limit analysis uses the two bound theorems of plasticity. The lower bound theorem: any stress field that is in equilibrium and nowhere exceeds yield gives a load that is safe, at or below collapse.
- `0:52:09` The upper bound theorem: any assumed collapse mechanism, with the work done by the loads set equal to the energy dissipated, gives a load at or above collapse. Squeeze the two together and you bracket the true collapse load.
- `0:52:25` But notice what is missing: displacements. Limit analysis jumps straight to collapse and never computes how far the foundation moves before it. So it has nothing to say about FLS or SLS, and the thesis sets it aside.

## S10_ContinuumPrimer  (0:52:41)


**Section 10 Background primer: stress, strain and three soil models**

- `0:52:47` Chapter 1 names three soil models: linear elastic, small-strain non-linear elastic, and linear elastic perfectly plastic with a von Mises criterion. To understand them we need a few ideas from continuum mechanics. This is background, kept to what the thesis needs.
- `0:53:04` Stress is force per unit area acting on a surface inside the material. The part perpendicular to the surface is the normal stress, sigma. The part along the surface is the shear stress, tau.
- `0:53:18` Strain is the deformation that results. Normal strain, epsilon, is change in length over length. Shear strain, gamma, is the change of a right angle: how much a square becomes a rhombus.
- `0:53:33` In a linear elastic material, stress is proportional to strain: Hooke's law. The constants are Young's modulus, E, and the shear modulus, G. They are linked through Poisson's ratio, nu: G equals E over two, one plus nu. The thesis mostly works with G.
- `0:53:51` For undrained clay the thesis-style analyses use Poisson's ratio ν ≈ 0.5. Why that value?
- `0:53:53` Pause here and think about it before the answer appears. For undrained clay the thesis-style analyses use Poisson's ratio ν ≈ 0.5. Why that value?
- `0:54:09` Clay has tiny pores, so water flows out very slowly. Under quick loading (a storm), the water has no time to drain: 'undrained'.
- `0:54:19` Water and grains are almost incompressible, so with no drainage the soil's volume cannot change.
- `0:54:26` For an elastic solid, zero volume change under any load means ν = 0.5. (Squeeze it one way, it bulges out the others by exactly enough.)
- `0:54:37` So then E = 2G(1+ν) = 3G, and soil behaviour is described by shear: stiffness G, strength sᵤ.
- `0:54:48` Here are the three soil models as shear stress against shear strain. First, linear elastic: a straight line, forever. Stiffness G is constant. This is the soil of oxCaisson-LE.
- `0:55:00` Second, non-linear elastic: the curve bends over, because soil stiffness falls as strain grows. This is the soil of oxCaisson-NLE.
- `0:55:09` Third, linear elastic, perfectly plastic: straight until the stress reaches the strength, then flat. On the flat part the soil yields, flowing at constant stress. This is the soil of oxCaisson-LEPP.
- `0:55:22` Now the most important difference, and it is easy to miss. Load each one, then unload it. Watch where each one returns.
- `0:55:37` Both elastic models return to zero: elastic means the energy is stored and given back, so nothing is permanent. The plastic model returns along a line parallel to its elastic slope, and stops short: a permanent strain is left behind.
- `0:55:54` So why can oxCaisson-NLE never predict a permanent tilt, while oxCaisson-LEPP can?
- `0:55:56` Pause here and think about it before the answer appears. So why can oxCaisson-NLE never predict a permanent tilt, while oxCaisson-LEPP can?
- `0:56:11` NLE is elastic, however curved. Every loading path is retraced exactly on unloading.
- `0:56:17` Remove the load and the displacement returns to zero. No memory, no permanent tilt, no yielding.
- `0:56:24` LEPP has a yield surface. Once a soil reaction reaches it, plastic displacement accumulates and stays after unloading.
- `0:56:32` This is exactly the thesis's reason why NLE reaches SLS (the curved response) but not ULS (failure and permanent displacement).
- `0:56:44` Why does soil stiffness fall with strain? Experiments on soil, background again, show this classic S-shaped curve. At very small strains, around ten to the minus five or less, the stiffness is its maximum, G nought. As strain grows, the stiffness falls steadily.
- `0:57:03` A common fitting form, shown as an illustration, is G over G nought equals one over one plus gamma over a reference strain, to some power. The physical reason is that grain contacts slip a little more at each increase of strain, so the skeleton becomes progressively softer.
- `0:57:22` The phrase small-strain non-linear elastic, the soil of oxCaisson-NLE, means precisely this: soil that follows such a curve, but remains elastic. Chapter 6 calibrates springs to it.
- `0:57:35` Last piece of the primer: the von Mises yield criterion used for oxCaisson-LEPP in Chapter 9. A material yields when a measure of its distortional stress, the square root of three J two, reaches the yield stress.
- `0:57:50` J two depends only on the differences between the principal stresses. Squeezing equally from all sides changes nothing: only distortion, change of shape, causes yield.
- `0:58:01` Why is a criterion that ignores all-round pressure a good model for undrained clay?
- `0:58:03` Pause here and think about it before the answer appears. Why is a criterion that ignores all-round pressure a good model for undrained clay?
- `0:58:19` In undrained loading, extra all-round pressure is carried by the pore water, not by the grains.
- `0:58:26` So adding pressure does not change the effective stress, and so does not change the strength.
- `0:58:33` Undrained clay therefore has one strength in shear, the undrained shear strength sᵤ, whatever the all-round pressure.
- `0:58:41` A criterion that depends only on distortion (Tresca or von Mises) captures exactly that.
- `0:58:49` To connect von Mises to clay strength, take pure shear: principal stresses tau, zero and minus tau. Then J two is one sixth of tau squared plus tau squared plus four tau squared, which is tau squared.
- `0:59:04` So root three J two is root three tau. Choosing the yield stress as root three s u makes the soil yield in pure shear exactly when tau reaches s u, the undrained shear strength. That is how the thesis's soil will be set up in Chapter 9.

## S11_MacroElement  (0:59:24)


**Section 11 Existing approach 1: the macro-element model**

- `0:59:31` The macro-element model, also called the force resultant model, is widely used for shallow foundations, including suction caissons. It describes the whole foundation only through its resultant global forces and moments, and the matching global displacements and rotations.
- `0:59:46` It makes no attempt to model what happens in the soil, element by element. The soil is a black box; only its total effect on the foundation is described.
- `0:59:58` Its three key parts. One: a yield surface, also called a failure envelope, that sets the largest allowable load combinations. A hardening law usually controls how it grows or shrinks.
- `1:00:11` Two: a flow rule that sets the plastic, meaning permanent, displacements during yielding.
- `1:00:17` Three: a linear elastic stiffness matrix that sets the elastic response inside the yield surface.
- `1:00:26` Picture the foundation's loads as a point in a load space, whose axes are the vertical force, the horizontal force, the moment, and so on. Here we draw just two of them, vertical and horizontal, divided by the vertical capacity V nought.
- `1:00:43` The yield surface is a closed surface around the origin, a bit like a rugby ball. In two dimensions, a parabola-shaped lens like this one, which is a common shape in the literature.
- `1:00:57` Inside the surface, the foundation behaves as an elastic spring, set by the stiffness matrix. Move the load point around inside: everything is recoverable.
- `1:01:09` On the surface, the foundation yields, and the flow rule says in which direction it moves permanently. Commonly the plastic displacement points outward, normal to a surface, here drawn straight up at the top of the lens.
- `1:01:24` And as the foundation is pushed further down, the soil under it is compressed and strengthened. A hardening law lets the yield surface grow, here as V nought increases.
- `1:01:37` Why would the yield surface close at both ends of the V axis?
- `1:01:38` Pause here and think about it before the answer appears. Why would the yield surface close at both ends of the V axis?
- `1:01:54` At V = 0, a foundation resting on soil (ignoring suction) has nothing pressing it down, so it can resist no horizontal load by friction.
- `1:02:05` At V = V₀, the soil under it is already fully used up carrying vertical load, so any horizontal load makes it fail.
- `1:02:14` In between, there is spare capacity, so H can be carried. The biggest H is somewhere in the middle.
- `1:02:23` So H_max rises from zero, peaks, and falls back to zero: a lens. (A suction caisson can also take some tension, which shifts the left end; Chapters 7 to 9 treat this properly.)
- `1:02:39` Its strengths are simplicity, because it has few inputs and outputs; computational efficiency, because its input space has few dimensions; and ease of coupling with structural analysis programs.
- `1:02:51` Elasto-plastic macro-element models have been developed for several kinds of shallow foundation, such as surface foundations and spudcans, for clay and for sand. For suction caissons, models have been proposed for clay by Cassidy and others in 2006, and for sand by Foglia and others in 2015.
- `1:03:11` It seems the ideal model, but it has key weaknesses. It tends to be overfitted to its calibration data, which usually comes from highly idealised soil profiles that may not match real seabeds.
- `1:03:24` For example, the Doherty and others 2005 model, calibrated for soil whose stiffness varies continuously with depth, performs poorly in multi-layered soil, as Suryasentana and others showed in 2017.
- `1:03:36` And its parameters mix soil and foundation properties together, because they describe the combined deformation of both. So a model calibrated for a rigid foundation is not accurate for a flexible one.
- `1:03:52` Here is overfitting in a picture. The blue points are calibration cases, all from one family of inputs, say soil whose stiffness rises smoothly with depth.
- `1:04:03` A flexible model, in red, can pass through every calibration point. Inside the blue band it looks perfect.
- `1:04:11` But the true behaviour, in green, carries on differently. Outside the calibration family, for example in layered soil, the red model goes badly wrong. It has learned the answers for the cases it was shown, not the mechanics.
- `1:04:27` Why does this happen to macro-elements in particular? A macro-element squeezes a whole three-dimensional soil body into a handful of global parameters. A layered profile redistributes the soil reactions along the skirt differently, and a few global numbers cannot know about that.

## S12_Winkler  (1:04:46)


**Section 12 Existing approach 2: the Winkler (spring) model**

- `1:04:52` The Winkler model is widely used for deep foundations such as piles. It replaces the soil continuum with a series of independent springs spread along the foundation, each giving the local soil reaction.
- `1:05:06` By the Winkler hypothesis, each local reaction depends only on the local displacement, at that point and nowhere else.
- `1:05:14` The p-y method for piles loaded sideways, and the t-z method for piles loaded along their axis, are both Winkler models, used in industry codes such as API and DNV. In p-y curves, p is the lateral soil reaction per unit pile length and y is the lateral displacement. In t-z curves, t is the shaft friction and z is the axial displacement.
- `1:05:40` In most existing Winkler models the spring law is non-linear, and looks just like thesis Figure 1.5: a straight part, then a curved part, then an ultimate limit. The main attractions are simplicity and computational efficiency.
- `1:05:58` Here is the picture to keep. Press a finger into jelly, and the surface dips around your finger too, because jelly is continuous. Press one spring in a bed of separate springs, and only that spring moves.
- `1:06:15` Real soil is like the jelly. The Winkler model treats it like the springs. The maths becomes very simple, and careful calibration of the springs, against 3DFE in oxCaisson, keeps the error small.
- `1:06:30` If real soil is like jelly, how can independent springs ever give the right answer?
- `1:06:31` Pause here and think about it before the answer appears. If real soil is like jelly, how can independent springs ever give the right answer?
- `1:06:48` For one particular deformed shape, the continuum produces one particular set of reactions.
- `1:06:54` You can always choose spring stiffnesses that reproduce those reactions for that shape.
- `1:07:00` The trick is to calibrate against the shapes that actually occur. A caisson is nearly rigid, so its skirt moves in a few simple patterns: shift, rotate, twist.
- `1:07:12` Calibrate the springs to 3DFE for those patterns and the error stays small. That is exactly oxCaisson's strategy (Chapters 3 and 4).
- `1:07:24` To see how simple the maths becomes, take the classic example: a long beam, or a pile, on Winkler springs. The Winkler hypothesis says the soil reaction per unit length, p, is the spring stiffness k times the local deflection y.
- `1:07:40` Beam theory says E I times the fourth derivative of y equals the load per unit length on the beam, and the soil pushes back with minus k y.
- `1:07:53` So E I y four-dash plus k y equals zero: one ordinary differential equation. Its decaying solution is an exponential times a cosine and a sine, with beta the fourth root of k over four E I.
- `1:08:08` The deflection dies away with distance, with a characteristic length one over beta. Compare that with solving a three-dimensional continuum: a single equation instead of hundreds of thousands. That is the attraction.
- `1:08:23` The Winkler model is more general than the macro-element model, so it can be used in many more situations. Its springs can be calibrated so that they are approximately independent of the foundation's own properties.
- `1:08:37` A flexible foundation can be modelled well, simply by using deformable structural elements for the foundation while keeping the same springs. A macro-element calibrated on a rigid foundation cannot do this.
- `1:08:50` Because the springs are local, the model allows local optimisation, such as varying the wall thickness down a monopile, as Kallehave and others did in 2015.
- `1:09:01` And it applies directly to any soil profile. Its price: because it ignores the interaction between springs, its prediction can drift from the true continuum behaviour.
- `1:09:13` Now the gap in the literature. A four-spring Winkler model for laterally loaded caisson foundations was introduced by Gerolymos and Gazetas in 2006, and used by Varun and others in 2009.
- `1:09:27` Its four springs are distributed lateral and moment springs along the shaft, plus a horizontal and a moment spring at the base, because a short, stubby foundation gets a lot of resistance through its base and through the rotation of its shaft. The PISA method for short monopiles, by Byrne and others, uses the same idea.
- `1:09:51` But the four-spring model was calibrated using solid caissons without skirts. So it ignores the deformation of the soil plug inside a suction caisson. At the time of writing, no Winkler model for suction caissons existed. Filling this gap is the starting point of the thesis.

## S13_FiniteElements  (1:10:12)


**Section 13 Existing approach 3: 3D finite elements (3DFE)**

- `1:10:17` The third approach is three-dimensional finite element analysis, 3DFE. It models the soil as a three-dimensional continuum. It is versatile and rigorous, and has been used widely for suction caissons.
- `1:10:30` It has been used to find caisson capacity in clay and in sand.
- `1:10:36` To study caissons in sand under transient vertical loads.
- `1:10:40` And to study problems other methods cannot easily tackle, such as the influence of seepage during the installation or extraction of caissons in sand.
- `1:10:50` Its drawbacks are a complex model set-up and low computational efficiency, which make it unsuitable for time-critical work. So in the thesis, 3DFE plays a different role. It is the truth against which the fast oxCaisson springs are calibrated and checked.
- `1:11:10` The finite element method in one sentence: chop a complicated body into many small, simple pieces, called elements, describe each piece with a simple law, and then make all the pieces agree with each other.
- `1:11:25` The pieces form a mesh. Their corners are called nodes. The unknowns of the problem are the displacements of the nodes. Everywhere else, the displacement is interpolated from the nodes.
- `1:11:38` The simplest element is a bar between two nodes. Stretch it, and it pulls back like a spring of stiffness E A over L: Young's modulus times area over length.
- `1:11:51` Written for both end nodes, the forces equal a two by two element stiffness matrix times the two end displacements. Notice the matrix: pull node two alone and node one is pulled too, with the opposite sign.
- `1:12:07` The matrix has a −1 off the diagonal. Why, physically?
- `1:12:08` Pause here and think about it before the answer appears. The matrix has a −1 off the diagonal. Why, physically?
- `1:12:23` Move node 2 to the right by u₂, holding node 1. The bar stretches by u₂.
- `1:12:30` The bar pulls node 2 back (force +k u₂ needed at node 2) and pulls node 1 forward (force −k u₂ needed at node 1 to hold it).
- `1:12:42` So one node's displacement creates force at the other node: that is the off-diagonal term.
- `1:12:48` In a continuum mesh, every node is coupled to its neighbours this way. This coupling is exactly what Winkler springs leave out.
- `1:13:01` Two bars in a row share node two. Add up each element's matrix into one global matrix, and node two collects stiffness from both bars: k a plus k b. This adding-up is called assembly.
- `1:13:16` However big the mesh, the result is one system of equations: the global stiffness matrix times the vector of nodal displacements equals the vector of nodal forces. Fix the supports, apply the loads, and solve for u.
- `1:13:31` For a three-dimensional mesh of a caisson in soil, there can be something like a hundred thousand nodes, each with three displacement unknowns. That is hundreds of thousands of equations, solved together. An oxCaisson model has a few dozen slices with six unknowns each. These counts are an illustration of scale.
- `1:13:55` When the soil is non-linear, the stiffness depends on the displacement, which is what we are trying to find. So the computer guesses and corrects. The standard way is Newton-Raphson iteration.
- `1:14:08` Start at zero. Use the current tangent stiffness to predict the displacement that would reach the target load.
- `1:14:16` Check the real curve there. The soil carries less than the target: the difference is the out-of-balance force, or residual.
- `1:14:24` Take a new tangent from the new point and repeat.
- `1:14:29` Within a few iterations the residual is tiny. Each iteration means building and solving K u equals F again. In 3DFE that is a huge system, repeated many times.
- `1:14:43` Here the three approaches sit side by side, with oxCaisson as the last row. This summary is worked from the thesis's review.
- `1:14:52` Macro-elements and Winkler models are very fast, but one is overfitted and the other did not exist for suction caissons. 3DFE is rigorous, but slow. oxCaisson takes the Winkler structure and calibrates its springs against 3DFE, aiming for the speed of the first two with the accuracy of the third.
- `1:15:13` Its own weakness is honest: it is accurate only as far as its 3DFE calibration reaches.

## S14_Family  (1:15:21)


**Section 14 How the oxCaisson family is organised**

- `1:15:26` oxCaisson is not one method but a family, all built on the Winkler framework of Chapter 2. The soil response is represented by soil reactions spread along the skirt, or concentrated at the caisson base. The methods are hierarchical: each builds on the one before. First, oxCaisson-LE, for a toy problem in which the soil is homogeneous and linear elastic. Chapter 3.
- `1:15:52` Second, an energy-based design method that relaxes uniform soil stiffness, so stiffness can change with depth. Chapter 4.
- `1:16:00` Third, flexible caissons: the rigid-caisson assumption is relaxed by modelling the skirt with deformable frame elements. Chapter 5.
- `1:16:08` Fourth, oxCaisson-NLE, for small-strain non-linear elastic soil. Chapter 6.
- `1:16:12` And fifth, oxCaisson-LEPP, a new elasto-plastic method. It combines the linear elastic springs with plastic yield surfaces, calibrated against 3DFE using linear elastic, perfectly plastic soil with a von Mises criterion. Chapter 9, built on Chapters 7 and 8.
- `1:16:30` Thesis Table 1.1 shows which limit states each method can check, with added columns for the soil model and the chapters.
- `1:16:39` All three cover FLS, because NLE and LEPP are extensions of LE: they keep its small-strain elastic stiffness. NLE adds SLS. Only LEPP adds ULS.
- `1:16:52` Why does the table look exactly like this?
- `1:16:54` Pause here and think about it before the answer appears. Why does the table look exactly like this?
- `1:17:08` A linear elastic model gives a straight line: exactly the FLS part of Fig. 1.5. It can never curve over, so no SLS or ULS.
- `1:17:18` A non-linear elastic model reproduces the curved SLS part. But it has no yield surface: it cannot say when the soil fails, and leaves no permanent displacement on unloading.
- `1:17:30` Only LEPP has a yield surface that defines the ultimate soil reactions, so only it reaches ULS.
- `1:17:38` Items 2 and 3 (depth-varying stiffness, flexible skirts) are not separate rows: they extend oxCaisson-LE.

## S15_Limitations  (1:17:46)


**Section 15 Limitations the author states**

- `1:17:53` First: only post-installation behaviour is studied. The caisson is wished in place. It simply appears in the ground, and the suction installation and its effect on the later response are not modelled.
- `1:18:07` In reality, installation disturbs the soil around the skirt, shown here in red, and this can change the stiffness and strength that the springs should have.
- `1:18:18` Second: the lid is assumed rigid, although recent field measurements by Shonberg and others in 2017 suggest it may not be.
- `1:18:27` Third: only monotonic six-degree-of-freedom loading is covered, that is, loads that increase steadily in one direction.
- `1:18:35` Dynamic effects are not considered either.
- `1:18:38` Fourth: the soil models are simplified versions of real soil behaviour, and only cohesive, clay-like soils are analysed. No results are presented for frictional soils, sand.
- `1:18:49` And fifth, a deliberate choice: instead of starting with an advanced soil model, the thesis begins with basic linear elasticity and adds one feature at a time, so that the mapping from 3DFE to oxCaisson stays clear at every step.
- `1:19:08` Why do the limitations matter? Studies of caissons under cyclic lateral loads, by Zhu and others in 2013, and under cyclic vertical loads, by Kelly and others in 2006 and Bienen and others in 2018, found that accumulated settlement grows with the number of cycles and with the cyclic amplitude. This sketch shows that trend qualitatively.
- `1:19:33` They also found that tensile loading comes with large displacements. So SLS may govern design under cyclic loading. oxCaisson-LEPP could be extended to model cyclic loading, but that is not done in this thesis.
- `1:19:48` A load far below capacity, repeated a million times. Why can it still cause trouble?
- `1:19:49` Pause here and think about it before the answer appears. A load far below capacity, repeated a million times. Why can it still cause trouble?
- `1:20:06` Each cycle leaves a tiny permanent displacement, even below the yield load, because real soil is not perfectly elastic (this is called ratcheting).
- `1:20:16` Tiny × a million can be large: tilt accumulates.
- `1:20:20` Repeated shearing can also change pore pressures in clay, softening it over time.
- `1:20:26` A model of monotonic loading cannot see any of this, which is why the thesis lists it as a limitation.
- `1:20:37` So watch out when applying the results. Real turbine loads are cyclic, many sites are sandy, and installation changes the soil. The framework can in principle be extended to all three, but the calibrated formulas cover monotonic loading of wished-in-place caissons in idealised cohesive soil.

## S16_OutlineNotation  (1:20:57)


**Section 16 The road ahead: outline, software and notation**

- `1:21:02` Section 1.4 outlines the remaining chapters. It is worth seeing how the pieces fit together, because the colours tell a story.
- `1:21:11` Chapter 2 builds the Winkler framework every model uses. Chapters 3, 4 and 5, in blue, are the linear elastic branch: uniform soil, depth-varying soil, flexible skirts.
- `1:21:22` Chapter 6, in green, is the non-linear elastic branch.
- `1:21:27` Chapters 7, 8 and 9, in gold, are the plasticity branch. Seven finds failure envelopes numerically, eight builds a framework for convex yield surfaces and plastic potentials, and nine produces oxCaisson-LEPP.
- `1:21:40` Chapter 10 puts the methods to work in a case study, and Chapter 11 sums up and looks ahead.
- `1:21:50` Unless stated otherwise, all finite element analyses in the thesis use the commercial program Abaqus, version 6.13.
- `1:21:57` Vectors carry an arrow. They are column vectors, with components listed in square brackets with a transpose. The transpose turns the row of components into a column.
- `1:22:08` Matrices are bold. As a rule, lower-case letters describe one slice of the caisson, local, and upper-case letters describe the whole caisson, global.
- `1:22:18` A tilde marks a normalised variable, which is always dimensionless. For example, a force divided by soil modulus times diameter squared has no units.
- `1:22:28` The dot product can be written either way. And remember: displacements means both translations and rotations, and loads means both forces and moments.
- `1:22:40` A worked example of the notation. Let P be a load of one hundred, zero and five hundred kilonewtons, and S the matching displacement: zero point zero one, zero and zero point zero zero two metres.
- `1:22:55` The work done is the dot product: one hundred times zero point zero one, plus zero, plus five hundred times zero point zero zero two. One plus zero plus one: two kilojoules.
- `1:23:08` Why must each load be paired with its 'own' displacement?
- `1:23:10` Pause here and think about it before the answer appears. Why must each load be paired with its 'own' displacement?
- `1:23:25` Work = force × the displacement in the direction of that force.
- `1:23:30` A vertical force does no work through a horizontal movement; a moment does work only through a rotation (M × θ, in kN·m × rad = kJ).
- `1:23:41` If P and S list their components in the same order (each load with its matching displacement), then P·S is exactly the total work.
- `1:23:52` Pairs like (V, vertical displacement) and (M, rotation) are called work conjugate. Chapter 2 uses this all the time, e.g. to make springs consistent with energy.

## S17_Summary  (1:24:04)


**Section 17 Chapter summary and check your understanding**

- `1:24:10` Offshore wind costs fell fast: £97/MWh in 2016 beat the £100/MWh target for 2020, mainly through bigger turbines and projects.
- `1:24:18` Monopiles become uneconomic for large turbines in deep water (> ~40 m). Jackets on suction caissons (Borkum Riffgrund 1, 2014) are a promising alternative.
- `1:24:28` A caisson sinks under its own weight, then is sucked in. In sand, upward seepage lowers penetration resistance. Reverse pumping removes it. Fast, cheap, quiet.
- `1:24:39` Wind farm design is a huge optimisation. Slow methods force a rough shortlist that can throw away the true optimum: lost opportunity cost.
- `1:24:49` 'Accuracy' means solving the assumed idealised model correctly, not matching reality.
- `1:24:54` FLS (near-linear), SLS (non-linear, displacement limits), ULS (capacity). Limit analysis covers only ULS, so it is excluded.
- `1:25:01` Macro-elements: simple, fast, easy to couple, but overfitted, and soil and foundation mixed (Doherty et al. 2005 in layered soil).
- `1:25:11` Winkler (p-y, t-z): general, soil separate from structure, but ignores spring interaction; none existed for suction caissons; four-spring model ignores the plug.
- `1:25:20` 3DFE: rigorous and versatile, but complex and slow.
- `1:25:24` oxCaisson: hierarchical Winkler family (LE, depth-varying, flexible, NLE, LEPP) calibrated against 3DFE. LE: FLS; NLE: FLS+SLS; LEPP: all three.
- `1:25:32` Speed-ups: 36 h of 3DFE vs < 1 s (Ch 3); 1.7 h vs 14 s (Ch 9).
- `1:25:40` Limitations: wished in place, rigid lid, monotonic only, no dynamics, cohesive soils only, simplified soil models; complexity added step by step.
- `1:25:49` Abaqus v6.13. Vectors: arrows, columns. Matrices: bold. Tilde: normalised. Displacements include rotations; loads include moments.
- `1:25:57` Now test yourself. Each question pauses so you can think before the answer appears. Try to answer out loud.
- `1:26:06` Why must a caisson design method be fast as well as accurate, when oil and gas managed with slow methods?
- `1:26:08` Pause here and think about it before the answer appears. Why must a caisson design method be fast as well as accurate, when oil and gas managed with slow methods?
- `1:26:28` Oil and gas uses a few one-off caissons: slow but accurate is affordable.
- `1:26:34` A wind farm has hundreds of foundations; optimising sizes and layout needs many iterations over a huge candidate space.
- `1:26:42` A slow method forces a rough shortlist, which may discard the true optimum: a lost opportunity cost.
- `1:26:51` What does suction do during installation in sand, besides pushing the caisson down?
- `1:26:53` Pause here and think about it before the answer appears. What does suction do during installation in sand, besides pushing the caisson down?
- `1:27:11` It drives upward seepage through the soil plug.
- `1:27:15` This lowers the effective stress in the plug, reducing resistance at the skirt tip and along the inner skirt (Houlsby & Byrne 2005b).
- `1:27:26` Match each limit state to the part of the load–displacement curve in Fig. 1.5.
- `1:27:28` Pause here and think about it before the answer appears. Match each limit state to the part of the load–displacement curve in Fig. 1.5.
- `1:27:46` FLS: the initial straight part (small loads, linear elastic).
- `1:27:50` SLS: the curved part, where displacement limits matter.
- `1:27:54` ULS: where the curve flattens at the capacity and displacements become excessive.
- `1:28:01` Give two reasons why a macro-element model calibrated for one situation may fail in another.
- `1:28:03` Pause here and think about it before the answer appears. Give two reasons why a macro-element model calibrated for one situation may fail in another.
- `1:28:21` It tends to be overfitted to idealised calibration profiles (Doherty et al. 2005 does poorly in layered soil).
- `1:28:29` Its parameters mix soil and foundation properties, so rigid-calibrated is not accurate for a flexible foundation.
- `1:28:38` What is the Winkler hypothesis, and what is its main physical shortcoming?
- `1:28:39` Pause here and think about it before the answer appears. What is the Winkler hypothesis, and what is its main physical shortcoming?
- `1:28:57` Each local soil reaction depends only on the local displacement: a row of independent springs.
- `1:29:04` It ignores interaction between neighbouring points of a continuum, so it can drift from continuum behaviour unless the springs are carefully calibrated.
- `1:29:15` Why could the four-spring caisson model (Gerolymos & Gazetas) not simply be used for suction caissons?
- `1:29:16` Pause here and think about it before the answer appears. Why could the four-spring caisson model (Gerolymos & Gazetas) not simply be used for suction caissons?
- `1:29:35` It was calibrated on solid caissons without skirts.
- `1:29:39` So it does not account for the deformation of the soil plug inside a suction caisson.
- `1:29:48` Why can oxCaisson-NLE not be used for ULS checks, while oxCaisson-LEPP can?
- `1:29:49` Pause here and think about it before the answer appears. Why can oxCaisson-NLE not be used for ULS checks, while oxCaisson-LEPP can?
- `1:30:07` NLE is non-linear elastic: it has no yield surface, so it cannot define the ultimate soil reactions under combined loads.
- `1:30:15` LEPP couples the elastic springs with yield surfaces representing the ultimate soil reactions, so it can predict failure.
- `1:30:25` That is the end of Chapter 1. Next, Chapter 2 builds the Winkler framework behind every oxCaisson model: slices, soil reactions, and how they add up to the caisson's response.
