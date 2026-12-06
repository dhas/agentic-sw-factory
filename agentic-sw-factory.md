# Software Factory

<!--
TODO (alignment pass):
- [x] #2 Reconnect "Capacity for Change": the opening frames everything around cycle capacity, but the gate, network, and agentic sections never return to it — even though the agentic payoff (disrupting human attention, cheap responsibility-moves) is a capacity argument.
- [ ] #3 Resolve the one-paragraph orphan "An Agentic Software Factory with Verification at the Center"; its two points already appear in the intro and the network bridge. Fold it in or expand it.
- [ ] #4 Deliver on the "advantages and disadvantages" / "where it holds or breaks" promise, or soften the intro. The body currently builds only the pro-verification case.
- [ ] #5 Fix the "issue" vs "finding" wobble in the gate section (evidence -> issues -> matrix "Issue location" -> findings). Settle on "finding" as the atomic term.
- [ ] #6 Minor: generic H1 ("Software Factory"); add a figure to the Agentic Gate Network section to mirror Figure 4.
-->

Software development can be understood as two connected feedback loops. In the inner loop, implementation produces candidate changes and verification either returns them for rework or approves them for release. In the outer loop, assurance evaluates each release in use, drawing on operational evidence and customer interaction, and its findings inform revisions that begin the next implementation cycle.

Automating this cycle in the form of a software factory has been a long-standing ambition, but one only unevenly realized in practice. In highly specialized cases, such as model-driven or formal-specification-driven development, parts of implementation have been automated. Across the broader range of software development, however, verification has proved most amenable to standardization and mechanization. The verification system integrates candidate changes, evaluates them, and either returns them for rework or advances them to release through activities such as builds, tests, static checks, and release processes. Automation has therefore concentrated in verification, making it the software factory's traditional center of gravity.

<img src="img/sw-dev-cycle.png" alt="The software development cycle, comprising an inner implementation and verification loop and an outer assurance loop" width="650">

*Figure 1: The inner implementation and verification loop and the outer assurance loop of the software development cycle.*

This classical software factory, built by standardizing and mechanizing the verification system, is now being disrupted by agentic AI. Agentic systems can automate activities without necessarily requiring them first to be reduced to fixed, mechanically executable procedures. Automation can therefore extend into the more open-ended work of revision, implementation, and assurance. This possibility has generated considerable debate and confusion about where agents should be introduced and how they should reshape the software factory.

In practice, agentic AI is creating potential new centers of factory-ization that challenge verification's traditional primacy. Implementation emerged first, progressing from AI-assisted code completion to fully fledged coding agents. Similar efforts are now taking shape in revision (specification, design, and architecture) and assurance (operational monitoring, incident analysis, and customer-feedback synthesis). Establishing a new center in any one of these activities increases the volume and pace of work flowing into the rest of the cycle, placing pressure on steps that have not developed at the same rate. Further, disrupting every step in the cycle simultaneously is rarely practical, especially while the cycle continues to deliver software to customers. Organizations must therefore decide where to establish new centers, how to sequence their development, and how the rest of the cycle should adapt. This creates a complex decision calculus.

This article examines the case for preserving the primacy of verification during the transition to an agentic software factory. In its favor is the traditional momentum of mature, verification-centric factories: organization, controls, responsibilities, capabilities, and investments have already accumulated around verification, providing an established center from which agentic automation can spread outward. Against it, an existing center of gravity is not necessarily the best center of activity. Verification can be far removed from the customer-centered work of assurance, where the value and performance of software are observed in use, and preserving its primacy may constrain opportunities elsewhere in the cycle. We therefore examine the advantages and disadvantages of keeping verification at the center of the agentic software factory.

## The Verification-Centric Software Factory

### Capacity for Change

Software changes, embodied in code and related artifacts, move through the development cycle toward release. Every cycle is designed, explicitly or implicitly, around a finite capacity to absorb these changes while keeping decisions reliable and feedback actionable. This capacity applies both to the size and complexity of an individual change and to the changes accumulated across the cycle.

Business plays a central role in setting the capacity the cycle is expected to support. Product strategy, delivery commitments, release cadence, investment, regulation, and risk appetite determine the required rate and scale of change and the cost the organization is prepared to bear. Change and project management translate these expectations into work decomposition, sequencing, ownership, and coordination, while engineering embeds them in architecture, team structures, tooling, and responsibilities.

Together, these choices size the cycle as a whole. Revision must frame coherent work, implementation must produce and rework it, verification must evaluate it, and assurance must relate observed outcomes back to their causes. The cycle's capacity is ultimately constrained by the stage least able to accommodate the demand placed on it; when that capacity is exceeded, feedback becomes slower, less reliable, or harder to act on.

### From Change to Release

Consider software developed through code changes in a single shared repository. Before a proposed change enters the main branch, it is checked for blocking issues and either returned for rework with feedback or allowed to proceed. Selected sets of merged changes are checked again before release and are likewise either returned for rework or released.

Each of these check-and-decide points can be seen as a **gate**. The **merge gate** evaluates an individual change, while the **release gate** evaluates an assembled set of changes. The item evaluated by a gate is its **candidate**: a proposed change at the merge gate and an assembled release at the release gate.

This basic merge-and-release structure is commonly mechanized through CI/CD, supported by the shared practices and capabilities associated with DevOps and platform engineering.

<img src="img/simple-sw-factory.png" alt="Merge and release gates operating over different information contexts" width="650">

*Figure 2: Merge and release gates, feedback paths, and the information context available to each gate.*

### The Gate as a Fundamental Decision Unit

A gate is where the inner loop of Figure 1 does its work, evaluating a development change and determining whether it may proceed. Seen up close, that single loop resolves into two: a **development loop** that carries the product forward as the gate evaluates it, and a **verification loop** that improves the gate's own checks from what those evaluations reveal. The rest of this section builds the gate up from these two loops, which recur at larger scale across the gate network and through the agentic transition that follows.

The development loop is the more familiar of the two. A development change enters as the gate's candidate, and the gate returns a pass-or-fail verdict with the findings that justify it. A passing change moves toward the next gate with its supporting evidence, while a failing change returns to its owners with findings that explain what must be addressed.

Reaching that verdict is a four-step sequence:

1. **Check.** Manual and mechanical checks examine the candidate and produce evidence. Manual checks apply judgement to intent, functionality, maintainability, and qualities that are difficult to encode. Mechanical checks provide consistent, repeatable evidence through builds, static analysis, policy rules, and automated tests.

2. **Classify.** The evidence becomes a set of issues, each placed in the matrix below. One dimension asks whether the issue lies in the development change or in the verification system used to judge it; the other asks whether it is blocking.

3. **Decide.** The gate applies its decision criteria and risk tolerance to the matrix. Any blocking issue fails the candidate; otherwise it passes.

4. **Route.** Development findings return to the implementation owners for rework. Verification findings reveal that the gate itself is weak, and feed the improvement loop described below.

| Issue location | Blocking | Non-blocking |
|---|---|---|
| **Development change** | An issue in the change must be resolved before it proceeds | An issue in the change is recorded but does not prevent it from proceeding |
| **Verification system** | An issue in verification prevents a reliable decision or leaves the change insufficiently verified | An issue in verification is recorded, but sufficient verification remains possible |

A verification finding points to a problem in how the gate judges changes rather than in any one change: a missing test, a check that misses defects or raises false failures, or unreliable test infrastructure. Resolving it requires changing the gate itself, through a **verification change** to a test or to the test infrastructure that tests depend on.

A verification change cannot simply be applied, because it alters how every future candidate is judged. It therefore earns its place in the gate through its own four-step sequence:

1. **Merge.** A test change, proposed from a test plan or prompted by a verification finding, passes through its own review and merge process before it is adopted.

2. **Use.** Once merged, the test runs as a mechanical check and contributes evidence to the gate's decisions.

3. **Learn.** Its behavior is observed as real candidates pass through. A test that misses defects, raises false failures, or proves unreliable produces a verification finding of its own.

4. **Improve.** That finding prompts the next test change, which re-enters the sequence at merge.

Test-infrastructure changes to data, tooling, environments, or pipelines follow the same path. This is the verification loop introduced above: the development loop improves the product, while the verification loop improves the gate that judges it, without letting an unproven change silently redefine how candidates are judged.

<img src="img/two-loop-gate.png" alt="A gate evaluating a development change through checks, an issue matrix, and a final decision, with a second loop for verification changes" width="650">

*Figure 3: A development change is checked, classified, decided, and routed. Development findings return it for rework; verification findings drive a second loop that merges, uses, evaluates, and improves tests and test infrastructure.*

The two loops describe how a gate operates. Its character is set by four design concerns that determine the confidence, cost, and speed of its decisions:

1. **Scope.** What the gate is accountable for establishing before a candidate may proceed, and therefore which checks it runs.

2. **Information context.** The information the gate may reason over when interpreting the evidence.

3. **Decision criteria and risk tolerance.** The rules that turn evidence into findings and a verdict, and the residual risk the gate will accept.

4. **Ownership.** Who maintains the gate and stands behind its decisions.

A merge gate tends toward a narrow scope, fast checks, local context, and team ownership, while a release gate assumes a broader scope, heavier checks, wider context, and cross-functional ownership. The same concerns, weighted differently, also describe how gates relate once there is more than one.

### Verification as a Gate Network

One merge gate and one release gate can verify a simple product. As the product grows into interacting components, built across multiple repositories and teams, no single gate can establish that every component is sound and that their combinations work together. Verification instead spreads across many gates, evaluating candidates at the change, component, subsystem, and complete-product levels. These gates and the flows between them form a **gate network** — the inner loop of Figure 1 at the scale of a whole product. Both of a gate's loops scale with it: development changes travel through many gates toward release, and the verification loop now operates across gates, since a weakness found at one may be best resolved by strengthening another.

Across many gates, these loops are closed by a complex set of forward and return paths. Forward paths carry passing candidates and their evidence from one gate to the next, so the development loop at any gate now depends on the verdicts reached below it. Return paths carry findings back to whoever can resolve them, and here the two loops diverge: a development finding may return to a single developer at a change, or fan out across several teams at the product level, while a verification finding leaves the development path entirely and routes to the owners of the affected tests or infrastructure. The deeper the network, the longer these paths and the more loops each change participates in, so a central requirement is simply that every return path reaches actors able to act on it.

Designing a network comes down to two questions. The first is the **distribution of responsibility**: which gates should exist and what each should be accountable for establishing. Placing a responsibility at a later gate buys broader context and authority but makes failures slower and costlier to correct; placing it earlier shortens the feedback loop but only works once that gate has the scope, information, tooling, expertise, and ownership to carry it. **Left-shifting** is the ongoing adjustment of this balance: a responsibility moves earlier once it can be met there reliably and economically, and it must bring its context, criteria, authority, and ownership with it.

The second is each gate's **participation in the network**: which other gates it connects to and what information passes between them. A gate depends on the evidence reaching it along its forward paths and on the findings it emits along its return paths, so its decisions are only as good as what its neighbors supply and what it passes on in turn. Deciding which gates share evidence, findings, and context is therefore as much a part of the design as deciding what each gate is responsible for.

<img src="img/complex-sw-factory.png" alt="A gate network with component, subsystem, and product release gates" width="650">

*Figure 4: A gate network with merge gates, hierarchical release gates, and feedback paths.*

CI/CD, DevOps, and platform engineering have made such networks practical at scale by automating the checks and flows, aligning ownership around fast feedback, and supplying reusable platform capabilities. The tooling, infrastructure, and working practices accumulated around them are a large part of why verification sits at the center of the software factory. That installed base is a strong starting point for agentic automation; what remains is to test how well it holds up under AI and where it must be redesigned.

## Transitioning from a Classical to an Agentic Software Factory

Machine learning and AI have long supported bounded activities across the cycle, such as effort estimation, defect prediction, test selection, and anomaly detection. Each improved a single task without asking the cycle to reorganize around it. Generative AI is different. It began with code completion in implementation, grew from completing fragments to writing substantial code, and, because tests, checks, pipelines, and deployment automation are also code, spread quickly into verification. Coding agents then extended it from assisting single tasks to carrying out sustained work across a whole stage.

A classical factory assumes that capacity grows slowly. It is sized for a rate and scale of change that rises gradually and predictably, with verification as its center of gravity. Generative AI breaks that assumption in two ways. The first is the size of the increase: capacity no longer rises gradually but jumps, as an agentic activity can suddenly produce far more change than the rest of the cycle was built to absorb. The second is where the increase lands: as noted earlier, these jumps occur at several stages at once, and each new center of gravity pushes more work into the stages around it faster than they have developed to receive it. When stages pull apart in capacity like this, the paths between them strain and the cycle risks coming apart under its own throughput.

The pressing questions are therefore no longer about individual tasks but about the cycle: how to accommodate a jump in capacity at a new center, and how to keep the cycle together when that jump lands unevenly across its stages. This article pursues one specific answer: that verification stays at the center of gravity, and that an agentic verification system can meet both needs in the short term. The following sections work through what that transition would look like and where it holds or breaks.

### An Agentic Software Factory with Verification at the Center

Two things make verification the natural place to start. The verification factory already exists: its gates, checks, ownership, and tooling are mature and operate at scale, so agentification has something concrete to build on rather than a blank slate. This is what makes a short-term response possible at all — the cycle can absorb the jump by strengthening an existing center of gravity rather than standing up a new one. And generative AI needs exactly what verification provides. Models produce plausible output with no guarantee that it is correct, safe, or fit for purpose, so their work is only trustworthy when something checks it. Pairing generation with strong verification is therefore not optional, and the gate is where that pairing already happens.

### The Agentic Gate as the Fundamental Unit

The **agentic gate** is the unit this transition builds from: a gate whose two loops are run with the help of agents. Its scope, criteria, and ownership are unchanged; what changes is that the effort-heavy work in each loop, the work that used to depend on scarce human attention, can now be carried by agents.

In the development loop, agents assist the checks that evaluate a candidate. `/review` brings judgement to the manual checks of intent, functionality, and maintainability, and `/run-test` exercises behavior directly where scripted testing is impractical, such as some forms of UI interaction. In the verification loop, agents assist the gate in improving itself. `/analyze` traces failures and surfaces tests that are weak, redundant, or unreliable, and `/write-test` turns those findings, and recurring issues raised in review, into the test changes that harden the gate. As before, every generated test change re-enters as a candidate and must pass the gate before it counts.

<img src="img/agentic-gate.png" alt="An agentic gate assisting review, test execution, analysis, and test generation" width="650">

*Figure 5: An agentic gate assists verification activities while treating generated test changes as candidates subject to verification.*

The effect is to let both loops run continuously rather than in slow, human-paced bursts. In a classical gate, review, failure analysis, test maintenance, and re-verification pass through many hands, and the context linking one finding to the next is easily lost. Agents hold that context, connect a current finding to recurring ones, and keep the verification loop turning fast enough to match the volume of AI-assisted change arriving at the development loop, all without loosening the gate's controls. This is how a gate accommodates the jump: it raises its own capacity to meet the increase arriving from a new center, so the stage once most constrained by human attention is no longer the one least able to keep up.

None of this comes for free. A gate that improves itself is one that allows agents to change how every future candidate is judged, and realizing that safely depends on careful engineering rather than on the mechanism alone. The discipline that every test change re-enters as a candidate has to be actively enforced, because a gate that is left to adjust itself can gradually weaken its own checks, relaxing an unreliable test instead of repairing it, or generating tests that confirm the behavior a candidate already has rather than the behavior it ought to have. Responsibility for what the gate establishes still rests with people who must audit the agents' judgement and watch the verification loop for drift, so the human effort displaced from running the checks is redirected rather than removed, moving into the work of designing, instrumenting, and supervising a loop that now turns faster than anyone can follow in real time.

Connecting agentic gates through the same forward and return paths yields an agentic gate network, letting the factory be agentified one gate at a time while each gate keeps its bounded authority and accountable decisions.

### The Agentic Gate Network

Agentifying a single gate changes that gate; agentifying every gate changes the network. The transition then acts at two levels.

At the **gate level**, the verification loop that was once rate-limited by human attention now runs continuously, and at every gate at once. Review, failure analysis, test maintenance, and re-verification no longer wait on scarce reviewers, so each gate can harden itself against the far larger volume of change arriving from AI-assisted development. This is a profound disruption of where human work sits: the labor that used to fill the gates is displaced, and people move from operating the checks to directing, auditing, and owning the gates that agents now run.

At the **network level**, the arrangement of gates itself becomes changeable. In a classical network the distribution of responsibilities is slow and expensive to adjust, because moving a responsibility means moving its checks, context, criteria, and ownership between teams. When agents carry much of that work, the cost of placing, moving, and duplicating a responsibility drops sharply, and the network's configuration becomes something that can be revisited continuously rather than settled once. Left-shifting stops being an occasional, deliberate project and becomes an ongoing optimization: responsibilities migrate to wherever they are now cheapest and most reliable to meet, and the network keeps rebalancing as the product, the agents, and the flow of change evolve.

The ability to move a responsibility cheaply is not the same as the ability to move it safely, and a configuration that can be revisited continuously can be destabilized just as continuously. When a responsibility migrates, its context, criteria, and ownership do not always travel with it intact, coverage can lapse where two gates each assume the other is accountable, and frequent rebalancing can turn into churn that no one fully understands. Treating reconfiguration as an ongoing optimization therefore calls for its own engineering, including explicit ownership of the network's shape, guardrails governing what may move and when, and a means of seeing the whole configuration at once, so that the fluidity of the network does not erode the accountable decisions its gates exist to make.

Together these levels address the two needs the transition raised. The gate level accommodates the jump: each stage raises its capacity to meet the larger volume of change. The network level keeps the cycle from pulling apart: when centers of gravity form at different stages and at different capacities, responsibilities can be moved, duplicated, and rebalanced across the network so that no stage is left as a fixed bottleneck straining the paths around it. A verification-centric agentic factory is therefore not a classical gate network with agents bolted on, but a network that can both strengthen its gates and reshape their configuration to keep the cycle in balance as capacity jumps unevenly.

<!-- TODO: long-term arc is deliberately provisional; develop once the short-term case is settled. -->
This is a short-term answer: it meets the jump by growing the center of gravity the factory already has. In the longer term, the same agentic gate model need not stay confined to verification. The forward and return paths that connect gates can reach into revision, implementation, and assurance, letting those stages be organized as gates in their own right and allowing new centers of gravity to form under a model the factory already understands. How those centers are established, sequenced, and balanced against verification is the harder question the agentic gate network leaves open, and the one the rest of this discussion must take up.
