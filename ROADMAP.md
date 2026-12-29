# Roadmap

The goal is a polished map of one well-chosen region of the Langlands program, with lessons that start from the ground up. It is not a map of the whole program.

Each milestone is planned at 4 to 6 hours and ends with something that works. Milestones 1 to 5 make up the first full version (the MVP).

## Milestone 0: one number, three roads (done)

- [x] Geometry, analysis and graph theory each compute a_p at level 11
- [x] A small interactive map, with a plain-text fallback
- [x] Tests against published values

## Milestone 1: browser map, with pictures for the three roads

The interface moves from the terminal to a local web page, served by Python's built-in web server and opened in your own browser. It stays fully offline. The maths does not change.

- [ ] A local page, started with the same command, that replaces the terminal interface
- [ ] Automated browser tests
- [ ] Geometry: a grid with the curve's points lit up
- [ ] Analysis: coefficients as coloured bars, above and below zero
- [ ] Graph theory: the two stations drawn with their connecting edges

**Done when** every road has a picture that changes with the prime, and the page works with no internet connection and no packages installed. The plain-text version still works.

## Milestone 2: the map as home screen, with a route finder

You set the rules, and the app works out the routes. Each method states what it needs, what it produces, what it costs and which theorem justifies it. Given a question, such as "find a_7 for this curve", the app searches those rules for every chain of steps that reaches the answer.

- [ ] Describe objects and methods as rules the app can search
- [ ] Find every valid route to an answer, run each one and check that they agree
- [ ] Say why a method cannot be used, for example when a level has no eta product
- [ ] Places and roads drawn as a map you can move around
- [ ] Explored places glow and unexplored ones are dimmed
- [ ] Each road shows its evidence: computed here, checked here, proved elsewhere or conjectured

**Done when** the three existing roads are found by the search instead of being listed by hand, adding a rule opens new routes without changing the search, and you can explore the map using only the keyboard or only the mouse.

## Milestone 3: lessons 1 and 2

- [ ] Clock arithmetic, with a clock to play with
- [ ] Squares mod p, and the pattern behind them
- [ ] A full proof of quadratic reciprocity, in plain English

**Done when** someone with school algebra can work through both lessons without outside help.

## Milestone 4: lesson 3 and more curves

- [ ] Lesson: counting points, and where a_p comes from
- [ ] The other levels whose weight-2 newform is an eta quotient
- [ ] More primes for each curve

**Done when** the geometry and analysis roads agree in tests at every level included.

## Milestone 5: the certificate

- [ ] Compute the Sturm bound for each level
- [ ] Check the coefficients up to that bound
- [ ] Explain which theorems the conclusion relies on, with references

**Done when** the app can show why a curve and its form match at every prime, not only at the ones tested.

## Milestone 6: modular symbols, part 1

- [ ] Build the space of modular symbols for a given level
- [ ] Check its size against the known formula

**Done when** the size is right for a range of levels, including 11. This milestone and the next are the hardest and the most likely to overrun. Milestones 8 to 10 do not depend on them.

## Milestone 7: modular symbols, part 2

- [ ] Compute a_p from modular symbols
- [ ] Open the topology road on the map

**Done when** the road agrees with point counting at level 11 and at level 37, which eta products cannot reach.

## Milestone 8: the algebra road

- [ ] Compute a_p at level 11 using quaternions
- [ ] Add the road to the map, with its picture and evidence

**Done when** it agrees with every other road at level 11.

## Milestone 9: patterns

- [ ] Sato–Tate charts: how the numbers spread out over many primes
- [ ] Quadratic reciprocity again, as the simplest Langlands connection

**Done when** the charts show the difference between ordinary curves and those with extra symmetry (complex multiplication).

## Milestone 10: finish

- [ ] The mystery number game: work out which object a few numbers came from
- [ ] A final lesson: the wider Langlands program, and what is still unknown
- [ ] Polish, a full read-through and a release

**Done when** a newcomer can install it, take the lessons and play the game from the README alone.

## Someday

- Weight-1 forms, and symmetric squares as a first taste of functoriality
- Gaps in the map, shown as open questions
- Regions beyond the Langlands program
