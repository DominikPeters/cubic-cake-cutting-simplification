# Historical scoring and the R1 reconstruction

The original v1 program was available for inspection in the earlier local workspace during this pass. It reproduced the 35-point historical estimate from [the old proposal](../pass30/report.md). The [archived originals](../../archive/v1/README.md) are now available. The v1 self-tests and pass-specific checks have also run successfully. The v1 inventory fingerprint recorded during the inspection was `582df3624e4eb8a6ba472590d5fd76df210418df569fadd021555e451dd800cb`.

| Inventory | Items | Named uses | IDs common to both |
|---|---:|---:|---:|
| Original v1 | 228 | 330 | 214 |
| [R1](../../rubric/README.md) | 228 | 366 | 214 |

IDs present only in v1 were `A.enter A.join A.pair A.select B.direct B.replace B.stop B.suppress I.bias I.classes I.entry I.fixed P.shared R.model`.

IDs present only in R1 were `A.bases A.classes A.entry A.layouts B.done B.outer B.proposedSplit B.select I.class I.debit I.price I.zero P.classes R.trial`.

Every one of the 61 proposed R1 retirements has an ID in both lists. This alone cannot transfer a retirement to v1. For example `A.deputy` covered compensating transfers in v1. R1 also names the neutral destination. Both applications need a replacement in the [audience proof](../two-child/audience.md) and [query audit](queries.md). An item with any surviving use is still counted in full.

Use R1 for all comparisons in the new folder. The old historical 35 and the new sensitivity score of 35 refer to different proposals and counting decisions. No v1 score for the combined proposal has been computed.
