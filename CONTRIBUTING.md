# Contributing

- Core principle: one answer, many roads. Every road says what can be seen from it.
- Road modules must not import one another. Their agreement only means something if they are independent.
- Label every claim honestly: computed here, checked here, proved elsewhere (with a reference), or conjectured.
- The app uses the Python standard library only. The one exception is Textual, which is optional and will go when the browser interface replaces the terminal one in milestone 1.
- Everything runs offline. For the browser interface, that means no web fonts, CDN scripts or outside images.
- Draw with SVG and simple 2D animation. Nothing may need a GPU or sound.
- The app must run straight from the project folder, without installing anything.
- Do not copy or translate code from GPL projects such as SageMath or PARI/GP. Work from published maths and cite it in REFERENCES.md.
- Write for a curious novice, in plain English.
- Nothing confidential or private is ever committed or pushed.
- Run the tests: `python -m unittest discover -s tests`
