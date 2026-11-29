# Software Factory

Software development can be understood as two connected feedback loops. In the inner loop, implementation produces candidate changes and verification either returns them for rework or approves them for release. In the outer loop, assurance evaluates each release, and its findings inform revisions that begin the next implementation cycle.

Today, the inner loop commonly operates in factory mode, while the outer assurance loop less often does. We therefore start by focusing on factory design for the inner loop.

Although the inner loop includes both implementation and verification, the factory model is most visible in verification. Implementation produces varied, open-ended changes; verification subjects those changes to repeatable checks and decisions, controls their movement toward release, and routes failures back for rework with feedback. The verification system therefore provides the organizing structure of the factory, even when implementation itself is less standardized.

## Gate-Based Verification

In a simple case, a product is developed through code changes pushed to a shared repository. Individual changes are merged into the main branch, and selected sets of merged changes are subsequently released as new versions of the product. Merge and release therefore form the two key steps in this simple factory.

Each step is controlled by a gate. The merge gate evaluates an individual change before it is integrated into the main branch. The release gate evaluates a selected set of merged changes before it becomes a product release. A **candidate** is whatever a gate evaluates: an individual change at a merge gate, or an assembled set of changes, components, or subsystems at a release gate. If a candidate satisfies the criteria of a gate, it proceeds. If it does not, it returns for rework together with feedback from the failed checks.

<img src="img/simple-sw-factory.png" alt="A simple software factory with merge and release gates operating over different information contexts" width="650">

*Figure 1: A simple software factory with merge and release gates, feedback paths, and the information context available to each gate.*

The figure also previews the different information contexts available to the two gates, a distinction examined below.

## Inside a Gate

A gate is a decision point that determines whether a candidate may proceed or must return for rework. Its operation can be understood through five concerns: its scope, the checks it performs, the information context available to it, the criteria used to evaluate risk, and ownership of the decision. Each concern affects the confidence, cost, and speed of reaching that decision.

### Scope

A gate's scope defines what it is empowered and accountable to decide. It identifies the candidate and the properties that must be established before that candidate may proceed. Scope bounds the gate's decision authority, but not the information it may consider or the checks it may perform. A gate may use wider system context to strengthen a decision within its scope and may perform checks that also support other gates.

### Checks

Each gate combines manual and mechanical checks. Manual checks apply human judgement to intent, ambiguity, and qualities that are difficult to encode, but they can be slow, costly, and variable. At the merge gate, this usually takes the form of code review focused on functionality and maintainability. At the release gate, it includes reviewing the proposed release against customer or stakeholder expectations.

Mechanical checks are consistent, repeatable, and scalable, but are limited to criteria that can be encoded or exercised. They include non-executing checks such as formatting, static analysis, type checking, dependency scanning, policy enforcement, and build validation, as well as automated tests. The balance between manual and mechanical checks therefore trades the reach of human judgement against the speed and consistency of automation.

Merge testing focuses on the individual change and its immediate effects through unit, component, and targeted integration tests. Release testing evaluates the assembled candidate through broader integration, system, acceptance, performance, security, and deployment tests. More extensive checks can increase confidence, but also increase execution cost and delay feedback. Merge gates therefore tend to favor fast, focused checks, while release gates can justify broader and more time-consuming verification.

### Information Context

A gate operates within a larger system context but reasons over the information assembled for its decision. The breadth of that information should be determined by what is needed to assess the gate's scope and associated risk. At the merge gate, it often centers on the change, the code it directly affects, and its immediate requirements and test results, but may include product-wide context where relevant. Release gates generally require broader context because their decision scope is broader, encompassing interactions between components, product requirements, stakeholder expectations, operational constraints, and overall risk. The tradeoff is between contextual breadth and the time and effort required to assemble and reason over it, not a boundary on what information is relevant.

### Decision Criteria and Risk

Checks produce evidence, but do not alone determine whether a candidate should proceed. A gate applies decision criteria to that evidence, taking into account the likelihood and consequences of failure, uncertainty in the available evidence, and the level of risk the organization is prepared to accept. A low-risk candidate may proceed with limited evidence, while a higher-risk candidate may require broader checks, stronger evidence, or additional review. The criteria also determine which failures are always blocking and when, if ever, residual risk may be accepted.

### Ownership

Ownership generally follows the scope of the decision. Development teams typically own merge gates, while broader release gates may be owned by cross-functional groups that include integration and acceptance testers, release managers, and product or business representatives. Broader and more specialized ownership can add expertise, independence, and stakeholder representation, but it also introduces coordination, handoffs, and queues that can slow the decision.

## Scaling Verification with Gate Networks

More complex products are often systems of interacting components. The verification challenge is to establish both that each component is sound and that the components work together as a system. Whether those components share a repository or are split across several is incidental.

Factories address this challenge by layering gates. Lower-level gates have scopes centered on changes and components. Higher-level release gates have progressively broader scopes covering combinations from subsystems to the complete system. The final product release is produced only after verification succeeds at each required level.

The **gate network** is the verification system within the software development cycle. It comprises the gates and the flows that connect them. It receives candidates from implementation, evaluates them at progressively broader scopes, and either returns them for rework with feedback or advances them toward release. Forward paths carry candidates and supporting evidence; return paths carry failed candidates and feedback to the teams responsible for rework.

The central design question in a gate network is how to distribute gating responsibilities to maximize delivery speed and confidence while minimizing cost. Placing a responsibility at a later gate can provide broader scope and context, but failures are then slower and more expensive to correct. Placing it earlier can shorten feedback cycles, but the gate must have the necessary authority, information, tooling, and expertise.

This allocation should evolve with the product, organization, and verification capabilities. **Left-shifting** is one example: a responsibility moves to an earlier gate once it can be performed there reliably and economically. This changes more than the timing of a check; the supporting scope, context, decision criteria, and ownership may also need to move.

<img src="img/complex-sw-factory.png" alt="A gate network with component, subsystem, and product release gates" width="650">

*Figure 2: A gate network with merge gates, hierarchical release gates, and feedback paths.*
