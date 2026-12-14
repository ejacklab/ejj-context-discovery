---
format_version: 1
id: ejj.context-discovery.practical-goal
kind: principle
category: architecture-and-design
severity: consider
checks: []
references:
  - ejj.context-discovery.objective-graph
  - ejj.context-discovery.intent-recovery-loop
  - ejj.context-discovery.material-gaps
---
# What would make the bridge request successful?

**Intent Recovery baseline · Worked example from the status report**

The chief asks for a stronger steel bridge. That establishes the requested work and the specified material. There is no evidence yet about the reason. A bridge may carry patients, crops or schoolchildren. Listing plausible uses cannot tell us which one motivated this request.

## Follow the evidence as it arrives

The following records are illustrative. Read them in order to see what each adds.

| Record | What it says | What becomes supportable |
| --- | --- | --- |
| R1 · Request | “Build us a stronger steel bridge.” | Keep the bridge, strength and steel requirements. Leave the underlying purpose open. |
| R2 · Chief's account | “When the crossing closes, villagers miss treatment at the hospital. We need them to get care in time, every time.” | The crossing helps villagers reach the hospital. The valued outcome is timely, reliable treatment. |
| R3 · Clinic note | “Even patients who arrive on time can wait past their treatment window.” | Arrival alone cannot guarantee timely treatment. Keep that limitation alongside the goal. |

R2 supports a practical reason for the request. R3 limits what a bridge can achieve. Neither supplies a load rating, a maximum wait time or permission to change the requested material.

## Test the means against the end

**If the bridge were completed perfectly, could the need still go unmet?** Yes, given R3. A patient could cross safely and still receive treatment too late. The clinic note challenges sufficiency without establishing that the bridge is useless.

**If no bridge were built, could the need still be met?** The records leave this open. They describe closures and delays but give no evidence about other routes or care options. A possible alternative is insufficient to establish that the bridge is unnecessary.

**What must survive a revision?** Suppose the clinic later confirms the waiting problem has been resolved. Revisit the delay claim and the sufficiency finding. Keep the chief's request and the treatment objective. The correction says nothing about crossing closures.

## Result with all three records

> The chief requests a stronger steel bridge because crossing closures have caused villagers to miss hospital treatment. Villagers need timely, reliable care. A stronger crossing may improve access, but treatment delays could still prevent success. Whether the bridge is indispensable remains open.

With R1 alone, stop after the request and identify the missing purpose. The difference between those two answers is the starting point for [testing material gaps](06-material-gaps.md).

See the [objective graph](03-objective-graph.md), the [interpretation loop](04-intent-recovery-loop.md) and the original [VFT case traces](https://github.com/ejacklab/ejj-intent-recovery/blob/ae81143adcc08cc6c4d2c0593c2fe85ae66f7463/docs/design/vft-case-traces.md).
