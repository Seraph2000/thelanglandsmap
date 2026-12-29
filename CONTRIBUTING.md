# Contributing

- Core principle: one answer, many roads. Every road says what can be seen from it.
- Road modules must not import one another. Their agreement only means something if they are independent.
- Label every claim honestly: computed here, checked here, proved elsewhere (with a reference), or conjectured.
- The maths uses the Python standard library only. Textual is optional and only for the interface. Everything runs offline.
- Do not copy or translate code from GPL projects such as SageMath or PARI/GP. Work from published maths and cite it in REFERENCES.md.
- Write for a curious novice, in plain English.
- Nothing confidential or private is ever committed or pushed.
- Run the tests: `python -m unittest discover -s tests`
