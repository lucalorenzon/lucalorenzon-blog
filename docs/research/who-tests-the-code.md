# Who tests the code: from separate testers to test-driven development

Gathered on 2026-11-30 and 2026-12-01 for the article on the style
guide ([card](../board/cards/write-an-article-on-the-style-guide.md)),
for its part on the debate on tests and agents. Each item says where
it comes from and how far it was checked. Nothing here is the
article's text: it is material, with its sources.

## The short answer

There was no clean move from one position to the other. Developers
wrote tests first already in the early 1960s; the strongest separation
of testers came in the 1970s and 1980s; Extreme Programming split the
work in two, leaving the programmer's tests to the programmer and the
acceptance tests to the customer; the separate testers' role was
dropped later, as an organisational choice, not by test-driven
development. No source found explains in one place *why* the practice
changed: the reasons are scattered, and naming one would already be
telling a story.

## Why tests were given to someone else

- **Glenford Myers, *The Art of Software Testing* (1979).** Chapter on
  the psychology of testing. Principle 2: "A programmer should avoid
  attempting to test his or her own program." Principle 3: "A
  programming organization should not test its own programs." The
  reason is psychological: whoever wrote the program wants to show it
  works, while testing means trying to break it; and a misunderstanding
  of the requirements is repeated in the author's own tests. Myers adds
  that debugging is done better by the original programmer. Wording
  checked on course pages that reproduce chapter 2, not on the 1979
  printing.
- **Gerald Weinberg, *The Psychology of Computer Programming* (1971).**
  Egoless programming: authors are the worst judges of their own code.
  Cited from memory, not checked.
- **IEEE 1012-1986**, *Software Verification and Validation Plans*.
  If an independent group performs verification, the plan states how
  it stays independent of development and maintenance. The split of
  independence into technical, managerial and financial is in a report
  of the National Research Council on critical software and in later
  versions of the standard, not in the 1986 text found.
- **Harlan Mills, Michael Dyer, Richard Linger, "Cleanroom Software
  Engineering"**, IEEE Software 4(5), September 1987, pp. 19–25. The
  developers do not run or debug their own code; they verify it as a
  team by reasoning, and a separate certification team runs statistical
  usage tests. The separate team is confirmed in a later paper by
  Linger (1993), not in the 1987 text, which was not read in full.

## How the practice moved

1. **Early 1960s, Project Mercury.** Half-day, time-boxed iterations;
   tests planned and written before each micro-increment, by the
   developers. Source: Craig Larman and Victor Basili, "Iterative and
   Incremental Development: A Brief History", IEEE Computer, June 2003,
   with Gerald Weinberg's recollection.
2. **1970s–1980s.** Myers, IEEE 1012 and Cleanroom, above.
3. **1990s, Microsoft.** The software development engineer in test
   (SDET) becomes a role of its own, with a common ratio of two
   developers to one SDET. Source: The Pragmatic Engineer.
4. **1990s, Kent Beck.** Beck says he "rediscovered" test-driven
   development: after writing SUnit he remembered an old programming
   book that said to take the input tape, type the expected output
   tape, and program until the real output matches. Title and author of
   the book are not documented; the source is Beck's own account.
5. **1999, *Extreme Programming Explained*.** Programmers write unit
   tests minute by minute with their code; the customer specifies the
   acceptance tests each iteration, and in a text by Beck of the period
   separate functional testers write tests from the client's point of
   view. Checked on secondary sources and one text by Beck, not in the
   book.
6. **2002–2003.** Ward Cunningham's Fit, tables for customer tests, and
   Beck's *Test-Driven Development: By Example*. Both dates cited from
   memory, not checked.
7. **2014, Microsoft.** The SDET role is retired for a single software
   engineer who tests their own code; a Microsoft post of the period
   says the company had followed "the philosophy that you should never
   test your own code". Outcomes are disputed, and the sources are
   blogs and newsletters, not official announcements.

## James Coplien

- **On the last responsible moment.** In his talk "The Dehumanisation
  of Agile and Objects" (GOTO 2017, from 30:14) he reads the thirteenth
  Toyota principle: "Make decisions slowly by consensus, thoroughly
  considering all options; implement decisions rapidly." Known only
  through a page by Ian Vellosa (2025-05-22), which quotes none of
  Coplien's own words on the term; the talk was not watched.
- **On unit tests, "Why Most Unit Testing is Waste" (2014)**, with a
  follow-up, "Segue". As reported by others: most unit tests add little
  value and effort belongs to tests of the whole system; most
  assertions in unit tests are pre- and post-conditions and invariants
  that belong in the production code. On who tests, a report says he
  keeps integrating testing into development as a good thing while
  criticising "over-the-wall, Hail Mary passes to the testers". The
  original essay could not be read (its site did not resolve on
  2026-12-01): every point here is second hand. Rebuttals: Henrik
  Warne (2014), JavaCodeGeeks.
- **Debate with Robert C. Martin**, JAOO 2007, published by InfoQ on
  2008-02-18 ("Coplien and Martin Debate TDD, CDD and
  Professionalism"). It started from Martin's claim that "nowadays it
  is irresponsible for a developer to ship a line of code he has not
  executed in a unit test". Topics: how to define test-driven
  development, whether it pushes a procedural style, design by contract
  against test-driven development, how much architecture up front.
  InfoQ's summary: Coplien objected less to the practices than to how
  they are applied, and on a concrete system the two did not differ
  much. No transcript was read.
- **What was not found:** a statement by Coplien on separate testing
  teams as such.

## What it may mean for the article

The agent's reading, not a thesis of any source: with an agent, the
one who writes the code also writes the tests, which is Myers's case
again. Matteo Vaccari's customer tests, kept as data, are heirs of
Extreme Programming's acceptance tests and of Fit's tables, the half of
the separation that was never dropped.

## Sources

- Myers, chapter 2, Purdue course pages:
  https://www.cs.purdue.edu/homes/bxd/307/MyersChap02.html
- Myers's principles, Auckland course slides:
  https://www.cs.auckland.ac.nz/courses/compsci230s1c/lectures/18MyersPrinciples.pdf
- IEEE 1012-1986: https://standards.ieee.org/ieee/1012/1468
- National Research Council, report on critical software:
  https://www.nap.edu/read/2222/chapter/4
- NIST FIPS 132: https://nvlpubs.nist.gov/nistpubs/Legacy/FIPS/fipspub132.pdf
- Cleanroom software engineering:
  https://en.wikipedia.org/wiki/Cleanroom_software_engineering
- Linger, Cleanroom (1993):
  https://userweb.cs.txstate.edu/~rp31/papersSP/LingerCleanroom1993.pdf
- Harlan Mills archive: https://trace.tennessee.edu/utk_harlan/18
- Larman and Basili (2003), copy at Aalto:
  https://mycourses.aalto.fi/mod/resource/view.php?id=1073920
- Martin Fowler, History of Iterative Development:
  https://martinfowler.com/bliki/HistoryOfIterativeDevelopment.html
- Beck's account, O'Reilly:
  https://www.oreilly.com/library/view/test-driven-javascript-development/9781782174929/ch01s02.html
- The Pragmatic Engineer, How Kent Beck shapes the software:
  https://newsletter.pragmaticengineer.com/p/how-kent-beck-shapes-the-software
- Using Acceptance Tests in Extreme Programming:
  https://informit.com/articles/article.aspx?p=167788
- Testing in XP, Auckland course slides:
  https://www.cs.auckland.ac.nz/courses/compsci230s1c/lectures/20TestingInXP.pdf
- The Pragmatic Engineer, How Microsoft does Quality Assurance:
  https://newsletter.pragmaticengineer.com/p/how-microsoft-does-quality-assurance
- Microsoft, Don't Call My Baby Ugly:
  https://learn.microsoft.com/en-us/archive/blogs/anitag/dont-call-my-baby-ugly
- Microsoft, Do SDETs dream of electric sheep?:
  https://learn.microsoft.com/en-us/archive/blogs/windowsmobile/do-sdets-dream-of-electric-sheep
- Ian Vellosa, Last Responsible Moment:
  https://vellosa.com/agile/last-responsible-moment/
- Coplien, The Dehumanisation of Agile and Objects, GOTO 2017:
  https://www.youtube.com/watch?v=ZrBQmIDdls4&t=1814s
- Coplien, Why Most Unit Testing is Waste (not read):
  https://rbcs-us.com/documents/Why-Most-Unit-Testing-is-Waste.pdf
- Route Fifty, Is unit testing of software a waste of time?:
  https://www.route-fifty.com/digital-government/2014/06/is-unit-testing-of-software-a-waste-of-time/316525
- Henrik Warne, A Response to "Why Most Unit Testing is Waste":
  https://henrikwarne.com/2014/09/04/a-response-to-why-most-unit-testing-is-waste
- InfoQ, Coplien and Martin Debate TDD, CDD and Professionalism:
  https://www.infoq.com/interviews/coplien-martin-tdd/
- InfoQ news, 2008: https://www.infoq.com/news/2008/02/martin-coplien-tdd
