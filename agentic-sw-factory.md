# Software Factory

<!--
TODO (alignment pass):
- [x] #2 Reconnect "Verification as the Throughput Ceiling": the opening frames verification as a throughput limit, but the gate, network, and agentic sections never return to it — even though the agentic payoff (disrupting human attention, cheap responsibility-moves) is a throughput argument.
- [x] #3 Resolve the one-paragraph orphan "An Agentic Software Factory with Verification at the Center"; its two points already appear in the intro and the network bridge. Fold it in or expand it.
- [ ] #4 Deliver on the "advantages and disadvantages" / "where it holds or breaks" promise, or soften the intro. The body currently builds only the pro-verification case.
- [x] #5 Fix the "issue" vs "finding" wobble in the gate section (evidence -> findings -> matrix "Finding location" -> verdict). Settle on "finding" as the atomic term.
- [ ] #6 Minor: generic H1 ("Software Factory"); add a figure to the Agentic Gate Network section to mirror Figure 4.
-->

Software development can be understood as two connected feedback loops. The inner loop turns revisions into candidate changes, then verifies those changes and either returns them for rework or approves them for release. The outer loop evaluates each release in use, drawing on operational evidence and customer interaction to inform the next round of revision.

The ambition of the software factory is to automate this cycle, but progress has been uneven. Specialized approaches such as model-driven or formal-specification-driven development have automated parts of implementation, while verification has proved far more amenable to automation across software development as a whole. Builds, tests, static checks, integration, and release processes can all be standardized and mechanized. As a result, automation has accumulated around verification, making it the traditional center of gravity of the software factory.

<img src="img/sw-dev-cycle.png" alt="The software development cycle, comprising an inner implementation and verification loop and an outer assurance loop" width="650">

*Figure 1: The inner implementation and verification loop and the outer assurance loop of the software development cycle.*

Agentic AI changes where that automation can reach. Unlike classical automation, it does not always require work to be reduced to a fixed, mechanically executable procedure. It can therefore take on more open-ended activities across revision, implementation, and assurance: from specification and architecture, through coding, to operational analysis and customer-feedback synthesis.

Each of these activities could become a new center of the factory. Implementation moved first, progressing from code completion to coding agents, but accelerating one part of the cycle increases the volume and pace of work flowing into the others. Those parts may not be ready to absorb it, and transforming the entire cycle at once is rarely practical while it continues to deliver software. Organizations must choose where to introduce agents, in what sequence, and how to adapt the rest of the cycle around them.

This article examines one response: preserving verification as the center of gravity during the transition to an agentic software factory. The case for doing so begins with the organization, controls, responsibilities, capabilities, and investments already built around verification. Together they provide an established base from which agentic automation can spread. The existing center, however, is not necessarily the best one. Verification is removed from the customer-centered work of assurance, where software's value and performance are observed in use, and preserving its primacy may constrain opportunities elsewhere. The sections that follow consider both the advantages and the limits of keeping verification at the center.

## The Classical Verification-Centric Software Factory

### Verification From Change to Release

Consider software developed through code changes in a single shared repository. Before a proposed change enters the main branch, it is examined for blocking findings and either returned for rework with feedback or allowed to proceed. Selected sets of merged changes are examined again before release and are likewise either returned for rework or released.

Each of these examine-and-decide points can be seen as a gate. The merge gate evaluates an individual change, while the release gate evaluates an assembled set of changes. The item evaluated by a gate is its candidate: a proposed change at the merge gate and an assembled release at the release gate.

This set of merge and release gates, commonly realized through CI/CD and supported by the practices and capabilities of DevOps and platform engineering, is the defining signature of the classical verification-centric software factory.

<img src="img/simple-sw-factory.png" alt="Merge and release gates operating over different information contexts" width="650">

*Figure 2: Merge and release gates, feedback paths, and the information context available to each gate.*

### The Gate as the Fundamental Verification Unit

<!--
Terminology note (examination forms): the open-ended vs. bounded distinction used below does not map cleanly onto standard V&V taxonomy. SWEBOK/ISTQB split verification on execution (static vs. dynamic) and, secondarily, on who performs it (manual vs. automated). The axis here is the boundedness/codifiability of the examination, which runs orthogonal to static/dynamic (static analysis is automated yet static) and avoids "manual," which agentic review breaks. There appears to be a genuine gap in standard terminology; "open-ended examination" and "bounded examination" are chosen to fill it.
-->

Verification is realized gate by gate. Each gate accepts a candidate and decides whether it may proceed, and the reliability of these decisions is what the factory ultimately rests on, making the gate its fundamental verification unit.

A development change enters as the gate's candidate, and the gate returns a pass-or-fail verdict together with the findings that justify it. A passing change proceeds with its supporting evidence, while a failing change returns to its owners with findings that explain what must be addressed.

At the heart of every gate is examination: the work of looking at a candidate closely enough to surface what is wrong with it. Everything else a gate does is downstream of examination. Reaching a verdict is a three-step sequence that begins with examination and then acts on what it surfaces:

1. Examine. Examination takes two complementary forms, distinguished by how tightly the procedure can be specified in advance. An *open-ended examination* is loosely bounded: it applies judgement to intent, functionality, maintainability, and other qualities that are difficult to specify ahead of time, following the evidence wherever it leads, and is the traditional domain of human review. A *bounded examination* is strictly specified: it reduces to a fixed, repeatable procedure — a build, a static-analysis rule, a policy check, an automated test — and for that reason can be executed automatically and identically on every candidate. The two are complementary, with bounded examination giving consistent, reproducible coverage of what can be codified while open-ended examination reaches the qualities that resist codification. Both produce findings: the concrete problems each form of examination surfaces.

2. Classify. Each finding is placed in the matrix below along two independent axes. The first is a *severity* judgement: applying the gate's decision criteria and risk tolerance to ask whether the finding is blocking. The second is an *attribution* judgement: asking whether the finding lies in the development change or in the verification system used to judge it. The severity axis determines the verdict — any blocking finding fails the candidate, and otherwise it passes — while the attribution axis determines where the finding must go next.

3. Route. Each finding is sent to whoever can act on it. Development findings return to the implementation owners for rework; verification findings enter the improvement loop for the gate itself. The routing is only as good as the finding that lands, which must carry enough context for its recipient to respond.

| Finding location | Blocking | Non-blocking |
|---|---|---|
| Development change | A finding in the change must be resolved before it proceeds | A finding in the change is recorded but does not prevent it from proceeding |
| Verification system | A finding in verification prevents a reliable decision or leaves the change insufficiently verified | A finding in verification is recorded, but sufficient verification remains possible |

A verification finding points to a weakness in the gate rather than in any one change — a missing test, a check that misses defects or raises false failures, or unreliable infrastructure — so resolving it means changing the gate itself. Because such a change alters how every future candidate is judged, it cannot simply be applied; it must earn its place through its own four-step sequence:

1. Merge. A test change, proposed from a test plan or prompted by a verification finding, passes through its own review and merge process before it is adopted.

2. Use. Once merged, the test runs as a bounded examination and contributes findings to the gate's decisions.

3. Learn. Its behavior is observed as real candidates pass through, and any test that proves ineffective or unreliable produces a verification finding of its own.

4. Improve. That finding prompts the next test change, which re-enters the sequence at merge.

Test-infrastructure changes to data, tooling, environments, or pipelines follow the same path.

A gate therefore runs two loops of its own, but they divide the work differently from the two loops of the software development cycle (Figure 1). Those two loops both improve the product: the inner loop builds and verifies it, the outer loop learns from it in use. A gate's two loops instead split between the product and the gate. Its *development loop* carries candidate changes to a verdict, moving the product toward release. Its *verification loop* turns verification findings into stronger tests and infrastructure, improving the gate itself so it stays sound as the product and its risks evolve. Keeping the two separate is what lets the gate improve the product and improve itself at once, without allowing an unproven change to redefine how future candidates are judged.

<img src="img/two-loop-gate.png" alt="A gate evaluating a development change through examination, a finding matrix, and routing, with a second loop for verification changes" width="650">

*Figure 3: A development change is examined, classified, and routed. Development findings return it for rework; verification findings drive a second loop that merges, uses, evaluates, and improves tests and test infrastructure.*

The two loops describe how a gate operates, but not how it is configured. Four concerns set that, determining the confidence, cost, and speed of a gate's decisions:

1. Scope. What the gate is accountable for establishing before a candidate may proceed, and therefore which examinations it runs.

2. Information context. The information the gate may reason over when interpreting its findings.

3. Decision criteria and risk tolerance. The rules that classify findings as blocking or non-blocking and so determine the verdict, and the residual risk the gate will accept.

4. Ownership. Who maintains the gate and stands behind its decisions.

These four concerns are the dials of a gate, and setting them differently produces different gates. A merge gate tends toward a narrow scope, fast examinations, local context, and team ownership, while a release gate assumes a broader scope, heavier examinations, wider context, and cross-functional ownership. The same dials determine how gates relate once there is more than one, which is where they are considered next.

### Verification at Scale Using a Gate Network

One merge gate and one release gate may be enough to verify a simple product. As the product expands across interacting components, repositories, and teams, however, verification must establish both that each component is sound and that the combinations work together. No single gate has the context to do all of this, so verification spreads across gates at the change, component, subsystem, and complete-product levels. Together, these gates and the flows between them form a gate network, extending the inner loop of Figure 1 to the scale of the whole product. The two loops continue across this network: development changes pass through successive gates toward release, while verification findings may reveal a weakness best resolved by strengthening a different gate.

Closing these loops across many gates requires a corresponding set of forward and return paths. Along the forward paths, passing candidates carry their evidence from one gate to the next, making each gate dependent on verdicts reached earlier in the network. The return paths carry findings to whoever can resolve them, but their destinations vary with the finding: a development finding may return to one developer or fan out across several teams, whereas a verification finding leaves the development path and goes to the owners of the affected tests or infrastructure. As the network deepens, these paths grow longer and each change participates in more loops, making it essential that every return path reaches actors able to respond.

The design of a gate network begins with the distribution of responsibility: which gates should exist and what each should be accountable for establishing. Assigning a responsibility to a later gate provides broader context and authority, but makes failures slower and costlier to correct. Moving it earlier shortens the feedback loop, provided that the receiving gate has the scope, information, tooling, expertise, and ownership to carry it. Left-shifting is an example of an adjustment of this balance, moving a responsibility earlier once it can be met there reliably and economically, together with the context, criteria, authority, and ownership it requires.

Responsibility must be considered alongside each gate's participation in the network: which other gates it connects to and what information passes between them. Because a gate depends on the evidence arriving along its forward paths and on the findings carried back along its return paths, its decisions are only as good as what its neighbors supply and what it passes on in turn. Network design must therefore establish not only what each gate is responsible for, but also which gates share evidence, findings, and context.

<img src="img/complex-sw-factory.png" alt="A gate network with component, subsystem, and product release gates" width="650">

*Figure 4: A gate network with merge gates, hierarchical release gates, and feedback paths.*

CI/CD, DevOps, and platform engineering have made such networks practical at scale by automating their checks and flows, aligning ownership around fast feedback, and supplying reusable platform capabilities. The tooling, infrastructure, and working practices accumulated around these networks help explain why verification sits at the center of the software factory, while also providing an installed base from which agentic automation can begin.

### Verification as the Throughput Ceiling

Built up gate by gate and composed into a network, the verification factory is sized to support a target throughput. That target reflects business needs such as delivery commitments, release cadence, and risk appetite, which determine how much change must move toward release, how quickly, and at what cost.

Embodied in the factory's gates, this throughput shapes the rest of the development cycle. Revision must frame work at a rate implementation can deliver, implementation must produce changes at a rate verification can evaluate, and assurance must absorb releases and return useful findings. No part of the cycle can sustainably exceed the limits of the verification factory without creating queues, delaying feedback, or weakening decisions.

Traditionally, verification has not necessarily been the binding constraint. Its automated builds, tests, checks, and release processes typically operate at a higher throughput than the more human-dependent work of revision, implementation, and assurance. The factory therefore sets an upper limit on the cycle without usually determining its actual pace. The question is how well this base, and the ceiling it sets, holds up under AI and where it must be redesigned.

## Transitioning from a Classical to an Agentic Software Factory

Machine learning and AI have long supported bounded activities across the development cycle, including effort estimation, defect prediction, test selection, and anomaly detection. Since these improvements remained local to individual tasks, the cycle did not need to reorganize around them. Generative AI has a wider effect. It progressed from completing fragments of code to producing substantial changes and then, because tests, checks, pipelines, and deployment automation are also code, spread quickly from implementation into verification. Coding agents extended that progression further by taking on sustained work across an entire stage rather than assisting with one task at a time.

The classical factory described above is configured for a target throughput, with verification setting a ceiling that has generally remained above the pace of its more human-dependent stages. Agentic systems disturb that balance by increasing output rapidly and unevenly. When coding agents accelerate implementation, they send more changes toward verification and can turn its previously non-binding ceiling into a bottleneck. Similar increases in revision, verification, or assurance create pressure in different parts of the cycle, while the paths between stages strain when their ability to handle change diverges.

The transition is therefore a problem of the cycle rather than of isolated tasks: the factory must absorb a sharp increase wherever agents are introduced without allowing its stages to pull apart. One short-term response is to keep verification at the center while raising the capacity of the gates that already realize it. Their checks, controls, ownership, tooling, and operating practices provide an established base for agentic automation, avoiding the need to create a new center of gravity before the existing one can cope with the additional flow of change.

Verification also addresses a shortcoming of generative AI directly. LLMs produce plausible output without guaranteeing that it is correct, safe, or fit for purpose, so greater generation must be matched by stronger evaluation. The existing gate structure provides the natural place for that pairing, making verification both a practical starting point for the transition and a condition for trusting the work agents produce.

### The Agentic Gate as the Fundamental Unit

Since the classical verification factory is built gate by gate, its agentic transition can begin at the same unit. A classical gate can be incrementally agentified through a compact set of agent commands, each taking on a bounded part of its existing work while leaving the gate's scope, criteria, and ownership intact:

1. `/review` performs open-ended examination, applying judgement to a candidate's intent, functionality, maintainability, and other qualities that resist a bounded procedure.

2. `/run-test` exercises the candidate and makes dynamic decisions during test execution, including which tests to run, how to prioritize and sequence them, and where to investigate further. It can also interact with behavior directly when fixed scripts are insufficient, as in some forms of UI testing.

3. `/analyze` traces test failures to their causes and determines whether each finding belongs to the development change or the verification system. It can therefore identify both changes that need rework and tests or test infrastructure that are weak, redundant, or unreliable.

4. `/write-test` turns verification findings and recurring review findings into test changes that harden the gate.

In the development loop, `/review` and `/run-test` surface findings in a candidate, while `/analyze` supplies enough diagnostic context for an engineer to decide whether the change should be reworked.

In the verification loop, the normal path runs from `/analyze` to `/write-test`, which turns a verification finding into a proposed test change for an engineer to consider. Findings from `/review` and `/run-test` can also enter this path when they reveal recurring problems or behavior the gate does not yet check.

Findings do not always need to close either loop autonomously. They can instead land with the engineer responsible for the corresponding development or verification change, who decides whether to accept, reject, or ignore the finding and any proposed response. Accepted work proceeds through the appropriate loop, while the classification made by `/analyze` determines its route.

Rejection and inaction are also useful outcomes. A rejected finding may expose a false positive, a poor diagnosis, or an unsuitable proposed change, while a repeatedly ignored finding may indicate that the gate is producing feedback that is not relevant or actionable. These outcomes provide evidence for refining the agents, checks, criteria, or routing so that the gate improves from the engineer's response rather than only from accepted changes.

<img src="img/agentic-gate.png" alt="An agentic gate assisting review, test execution, analysis, and test generation, with engineers responsible for development and verification changes" width="650">

*Figure 5: Agent commands assist the gate, while engineers remain responsible for acting on development and verification findings and for submitting the resulting changes.*

Every accepted test change must re-enter as a candidate because changing a test or its infrastructure changes how future candidates will be judged. Without that constraint, an agent could weaken the gate by relaxing an unreliable test instead of repairing it, or by writing tests that confirm existing behavior rather than the behavior the product ought to have.

### The Agentic Gate Network

> TODO: Examine network-wide feedback and feedforward more deeply, including how evidence, findings, decisions, and engineer responses move between gates and shape changes elsewhere in the network.

Connecting agentic gates through the existing forward and return paths extends the transition from individual gates to the network as a whole without turning the network into a single autonomous system. Each gate retains its bounded scope and accountable owners, so the factory can introduce agent commands one gate at a time while preserving the structure of the classical network.

At the gate level, the same compact set of commands reduces the effort required to review changes, run tests, diagnose failures, and propose stronger checks. Engineers continue to decide which findings and changes to accept, but agents prepare more of the work around those decisions and carry context between them. Applying this model across many gates allows their verification loops to respond more consistently to the larger flow of AI-assisted change.

At the network level, reusable agent commands lower the cost of placing or duplicating verification work across gates. They can also bring together findings, evidence, and engineer responses to reveal where the distribution of responsibility is no longer effective. Failures repeatedly found late may indicate that a responsibility should move earlier, while findings that are often rejected or ignored may show that a gate lacks the context to judge them or is producing feedback for the wrong owners. Agents can use these signals to propose changes to the network, including left-shifting a responsibility or strengthening the participation between gates.

Those proposals still require accountable owners to decide whether they should be adopted. Moving a responsibility safely means moving its checks, context, criteria, and ownership together; otherwise coverage can lapse between gates or become subject to conflicting decisions. The network therefore needs explicit ownership of its shape, guardrails for what may change, and a way to inspect the resulting configuration as a whole.

Together, these changes address both sides of the transition. Strengthening individual gates helps verification absorb the additional flow of change, while using evidence from across the network helps the factory rebalance responsibilities as new constraints emerge. The result is not a classical gate network with agents added indiscriminately, but a network that can evolve incrementally without giving up bounded authority or human accountability.

> TODO: Examine more deeply how the agentic factory could extend over the longer term from verification as its existing center of gravity into revision, implementation, and assurance, including how new centers should be established, sequenced, and balanced.
