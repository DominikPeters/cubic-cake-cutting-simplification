#!/usr/bin/env python3
"""Cubic cake-cutting design inventory. Python 3.9+, no dependencies.

python3 cubic_simplicity.py                     # compare the examples
python3 cubic_simplicity.py --inventory         # all items with active uses
python3 cubic_simplicity.py --export baseline   # baseline as JSON
python3 cubic_simplicity.py --export pairs      # example change as JSON
python3 cubic_simplicity.py my-change.json      # review a change
python3 cubic_simplicity.py --test              # accounting checks

Use a change file to record a new design, never delete a row from the baseline
to get a better score. Read the accompanying scorecard for the counting rules.
This program checks the bookkeeping. It cannot verify a cake-cutting theorem.
"""
import argparse
import copy
import hashlib
import json
from pathlib import Path
from fractions import Fraction

VERSION = "Trial revision · v1"
SOURCE = "7e35f195a8dedc1ef86242293a5941fb7af4c7f9"
SOURCE_NOTE = ("Provisional design inventory reconstructed from the last research "
               "pass on top of " + SOURCE + ". The local checkout is the source "
               "paper. The revised PDF and patch were unavailable here. Section "
               "numbers refer to the research revision. These counts describe "
               "the listed contracts, not a certified complete extraction.")
AXES = {
    "A": ["Rules", "A distinct construction, query policy or computational method. Reuse one ID for identical actions with different inputs."],
    "B": ["Branches", "An extra outcome that changes a subsequent action or commitment. A genuine k-way choice contributes k minus one. Ignore a rewritten test."],
    "R": ["Recursive calls", "A distinct kind of solver subproblem with its own induction input or way of using its result. Repeating one kind does not add a type."],
    "I": ["Handoffs", "An independently breakable promise consumed at a later stage, iteration or level. Count the meaning even when several promises are packed together."],
    "P": ["Arguments", "A nontrivial inference with its own failure mode or proof method. Share one uniform derivation. Include progress, precision and cost arguments."],
}
SECTIONS = {
    "core":"Allocation and payment",
    "schedule":"Trial scheduling",
    "model":"Representatives and prices",
    "stock":"Stock and placement",
    "audit":"Verification and settlement",
    "progress":"Graph progress",
    "compile":"Physical division",
    "market":"Approximate allocation",
    "cost":"Query accounting",
}
# Anchor is a section, not a count unit. Uses name distinct consumers or cases.
# One row = stable ID | reference | comma-separated users | semantic description.
ROWS = r"""
[core]
A.support|2.3|payment,initial credits,terminal model|Optimize the open matching and compute nonnegative supporting prices
A.raise|2.3|payment,verified lists|Increase all high-loss entries together to force individual slack
A.pay|C.1.2|local progress,verified lists,last level|Cut priced grants and a positive tail, then audit the physical readings
A.components|C.1.1|entrance,post-payment|Contract a matching and separate strong components
A.statistic|C.1.2|failed grant,measured return|Build separated fractional awards from a statistic with a gap
A.null|C.1.2|entrance,effective residue,compiler|Freeze null readers and protect the positive side
A.short|B.5|two agents|Use the direct two-agent procedure with inherited holdings
B.single|B.5|population entry|Give the remaining cake to a sole agent
B.two|B.5|population entry|Use the two-agent rule instead of a general launch
B.null|C.1.2|entrance,effective residue|Mixed positive and null rows require a division
B.allnull|C.1.2|entrance,effective residue|All-null rows allow termination at favorites
B.split|C.1.1|entrance,post-payment|A graph without matching coverage triggers a component division
B.fail|C.1.2|local progress,verified lists|A failed grant or tail reading yields a measured return
R.groups|B.7|real divisions|Solve proper population groups with inherited holdings and guards
I.dominate|C.1|later grants,group division,final assignment|Each retired rival has a witness beating all future additions
I.open|B.1|launch,post-payment|Fixed scores and a matching obey the entrance shortfall in residue units
I.plan|C.1.2|measured division,component division,null division|An outside-group advantage survives the specified unallocated margin
P.chain|C.1|later grants,group division|Follow a witness through later retirements to a surviving comparison
P.dual|2.3|payment,private slacks,certificate tests|Cancel prices to identify matching loss with summed nonnegative slack
P.price|2.3|entrance shift,terminal model,trial support|Bound the total price by path lengths and the entrance shortfall
P.raise|2.3|forced payment|Prove simultaneous raising preserves the original optimum
P.tail|C.1.2|local progress,verified lists|Convert a successful reading tolerance to domination and next-tail accuracy
P.component|C.1.1|component division|Order the components and retain cross rivals until margins are supplied
P.measured|C.1.2|measured division|Use a centered statistic to protect both sides while preserving inside comparisons
P.null|C.1.2|mixed rows,frozen labels|Resolve null comparisons without dividing by a zero value
[schedule]
A.enter|B.6|genuine entrance,enclosed entrance|Choose a direct level by edge count or descend one level
A.scales|B.6|scale choice|Use depth-dependent degree ratios and choose the terminal depth against the overhead polynomial
A.quota|B.6|slot execution|Accumulate child weights to a larger target on the later slot
A.early|C.6.6|first slot|Check a proposed list on its restored table before launching its alternative
A.pair|C.6|trial setup,opposite layout|Prepare disjoint working pieces from a common saved entrance
A.replay|B.1|accepted list|Install a verified list in order, preserving all child batch boundaries
A.cap|B.1|new local payment,new terminal payment|After a full successful test cap newly recorded continuing closures at K
A.finish|C.6.7|last level|Use one representative and split the working piece by prices plus equal surplus
B.depth|B.6|model setup|At the terminal depth complete the modeled trial directly
B.direct|B.6|level selection,placement|Distinguish genuine from inherited entrances
B.early|C.6.6|first slot|An immediately verified list skips the opposite trial
B.stop|B.1|slot execution|A terminal proposal stops a slot before it is full
B.replace|B.1|paired audit|Replace the proposed child sequence with a current-level outcome
B.cap|B.1|new continuing payment|Truncate an oversized new batch while retaining its other rivals
R.model|B.1|trial execution|Invoke the next depth on a speculative residue, then verify in incoming values
I.entry|C.6.1|paired audit,alternative slot|Retain a consistent entrance graph and allocation for rollback
I.list|C.6.1|ordinary return,ancestor payment|Every listed edge keeps its individual witness and original position
I.weight|B.6|quota check,return to caller|Pass the aggregate verified weight of a stopped child to its caller
I.memo|C.6.6|paired recheck|Preserve the early payment choices and legal cut replies for the paired test
I.winner|B.6|discarded-work bound|An ordinary retained list must have met the last attempted slot's target
P.early|C.6.6|paired recheck,discarded-work bound|Every ordinary acceptance in the paired test would pass its candidate test alone
P.overshoot|B.6|quota check|Bound the last child overshoot uniformly at every level
P.reject|B.6|discarded-work bound|Bound the total weight of all slots abandoned at a replacement
P.product|B.6|discarded-work bound|Sum the earlier slots and iterate the convergent overhead product
P.cap|B.1|new local payment,new terminal payment|Keeping extra beaten rivals preserves the matching cover and next tolerance
P.finish|C.6.7|terminal model|Equal surplus preserves every modeled favorite with empty held residue
[model]
A.join|B.4|dense launch|Join entire incoming classes before selecting heavy components
A.select|B.4|dense launch|Select a component by one reader's heavy degree and name a representative
A.shift|B.5|conversion|Shift the base targets and caps by the same centered entrance prices
A.cycles|B.2|price construction,private payment|Greedily set aside edge-disjoint four-cycles of maximum imbalance
A.skeleton|B.2|price construction|Store a four-cycle-free set and interpolate skipped entries along three edges
A.grid|B.2|price construction|Correct deficits downward on a radix grid with shared digit marks
A.convert|C.3.4|model entrance,comparison test|Convert an amount to whole copies and a residual prefix on the slot
B.suppress|B.4|dense launch|Keep incoming classes when the heavy component is too small
B.private|C.6.2|pricing,reading|Use shared private readings instead of public incidence readings
B.clip|C.6.2|model entrance|Clip a large rival deficit before conversion
B.store|B.2|price construction|Reconstruct a deficit when its edge completes a stored four-cycle
I.classes|B.4|common mate,grant pooling|A private label stays inside one class through later mergers
I.fixed|C.6.2|child entry,verification|Shared measures on new cake preserve individual old scores
I.bias|B.2|discrepancy reserve,old-price payment|One-sided price error is uniformly capped in both slots
P.public|B.4|public budget,descendant grants|Charge a label at first lightness or a row at first suppression
P.shared|B.4|common mate,grant pooling|Use whole-class mergers and monotone edge loss to preserve privacy
P.shift|B.5|model entrance|Center the credits to keep the base feasible and matched deficits zero
P.clip|C.6.2|model entrance,verification|Prove a clipped rival stays unmatched and its comparison is conservative
P.size|B.2|launch budget|Count common neighbors and set-aside edges to bound the number of marks
P.grid|B.2|model entrance,discrepancy reserve|Bound interpolation error and realize the correction with a constant number of digits
P.cycles|B.2|old-price payment|Convert the selected alternating sums into k distinct large slacks
[stock]
A.panel|C.3.2|stock construction|Measure a public panel with promoted backups and choose the median cutoff
A.bits|C.3.1|common mate,neutral placement,comparable stock|Split reader blocks on threshold bits to select front labels
A.joint|C.3.1|comparable stock|Optimize the matching and orientations with the mate correction
A.angle|C.4.3|nonneutral placement,terminal placement|Pair terminals in trees to pack edge-disjoint cycles through a reader
A.orient|C.3.1|comparable stock,nonneutral placement|Place a mate at an opposite sign on the cycle and enumerate orientations
A.fees|C.6.3|neutral placement|Post front maxima and back minima, then pay the realized front fees
A.heads|B.3|direct fine stock|Match nonneutral pairs to heads through nonpendant readers
A.topup|B.3.3|single movable piece|Enlarge the cutoff by a latest-mark prefix covering head audiences
A.move|B.3.3|single movable piece|Offer alternative placements by swapping a movable piece with eligible backups
B.comparable|C.3.2|stock classification|Enough disjoint separated pairs permit a comparable-stock batch
B.equal|C.3.2|stock classification|Empty cutoff requires no comparison batch
B.fixed|C.6.3|nonempty cutoff|A null cutoff reading calls for fixed placements with no nominations
B.mate|C.6.3|fine stock|Enough neutral mates permit the threshold placement with fees
B.flat|C.3.1|comparable stock|Enough nearly constant mates permit joint maximization
B.heads|B.3.2|direct fine stock|A small pair-to-head matching selects the movable-piece construction
I.near|C.3.2|backup swaps,failed transfers,signed exchanges|Eligible backups satisfy the required per-reader movement error
I.host|C.6.2|interval refund,signed exchanges,failed transfers|Inactive whole hosts remain intact and disjoint in the opposite layout
I.fees|C.6.3|neutral verification,fee release,settlement|Provisional column fees have a common cap and a bounded total
P.panel|C.3.2|stock classification|Median order statistics and promotion give enough eligible pieces even with ties
P.bits|C.3.1|common mate,neutral placement|Count split blocks to force distinct deletions or monochromatic separation
P.joint|C.3.1|comparable stock|A wrong bit improves the joint objective even with mate error
P.pack|C.4.3|nonneutral placement,terminal placement|Pair terminal paths and bound conflicts to obtain enough cycles
P.orient|C.3.1|comparable stock,nonneutral placement|Telescope scores and average orientations to force alternating weight
P.front|C.6.3|neutral verification|Show the matched front realizes its post and each wrong bit loses a gap
P.heads|B.3.2|direct fine stock|Use the matching cover or the second heavy edge to control missing angles
P.topup|B.3.3|single movable piece|Control the cost of moving the piece while retaining a score witness
[audit]
A.compare|C.1.4|valuation transfer,raw angle check|Align opposite interval lists, cancel overlaps and take equal-reference arms
A.dyadic|C.5|valuation transfer|Realize a fractional region by dyadic bisection favoring the lighter true half
A.worst|B.5|valuation transfer|Choose the worst comparison after subtracting the row's own allowance
A.reserve|C.6.4|error coverage|Mark the largest discrepancy or private-price demand and extend for signed arms
A.compensate|C.3.3|error coverage|Spread the withdrawal over a tree of compensating transfers
A.refund|C.1.2|failed compensation|Refund two removed subpieces from distinct intact hosts
A.screen|C.6.4|effective shares,restored shares|Screen relative shares to expose a new separating statistic
A.settle|B.5|inherited measurement|Pay out the caller's calibration residue and test its physical grants
A.install|C.6.4|ordinary verification,graph return|Rebuild actual losses and verify every proposed deletion by payment
A.signed|C.3.3|dense exchange,terminal exchange|Move equal-reference arms between whole eligible hosts
A.privatePay|B.2|small price-funded tail|Pay for k private incidences on the actual full entrance graph
A.record|C.6.3|angle conversion,failed nomination|Record a working interval whose share disagrees relative to the cutoff
A.opposite|C.6.4|recorded interval|Recover the intact slot in the other layout and refund the minimum share
A.release|C.6.4|division with fees|Remove provisional rates and recenter the statistic on the released account
B.measure|C.6.2|stock measurements,conversion|A failed entrance measurement yields a division before payment
B.transfer|C.6.4|error coverage|A failed compensating transfer requires the saved source layout
B.bite|C.6.4|failed compensation|A large removed share supports a split rather than restoration
B.share|C.6.4|effective shares,restored shares|Share variation justifies a measured division
B.significant|C.6.4|held piece,opposite layout|A significant held share allows the child's verified outcome to stand
B.measured|B.5|significant lift|A measured proposal requires settlement rather than payment of deletions
B.funded|C.6.4|small tail|An affordable funded discrepancy replaces calibrated placement
B.price|C.6.4|error coverage,small tail|A private-price attainer uses a different funding witness
B.record|C.6.4|calibrated exit|A recorded disagreement forces the opposite-layout check
B.fee|C.6.4|division with fees|A division still carrying provisional fees needs release
I.budget|B.5|transfer,settlement,fee release|The sum of individual relative shortfalls stays within the depth allowance
I.density|B.5|two refunds,interval refund,compiler|Effective residue density stays uniformly bounded away from zero
I.stat|B.5|settlement,fee release,measured division|A named statistic and its witness pair retain a usable gap on the actual account
I.guard|C.6.1|trial stop,payment replay|Every retired comparison has enough margin in the modeled held units for transfer
I.intact|C.6.4|failed compensation,failed payment|A failed test leaves a specified unspent matching and layout available
I.signal|C.6.4|small tail,restored test|The reserve covers every error and its attainer witnesses a controlled signal
I.nominate|C.6.3|angle check,calibrated exit|Each passing cycle supplies a distinct candidate with a tested raw gap
P.compare|C.1.4|valuation transfer,raw angle check|Convert adverse aggregate excess into one comparable interval pair
P.dyadic|C.5|valuation transfer|Bound the lighter-half subset in both measures at logarithmic cost
P.list|C.5|verification|Encode signed comparisons with refunds and control the loss from choosing one pair
P.reserve|C.6.4|error coverage,small tail|Bound all demands by the last mark and recover the signal after extension
P.compensate|C.3.3|error coverage|Sum transfer-tree imbalances to a common debit with bounded error
P.refund|C.1.2|failed compensation|Recover a separating statistic or a small restorable share after two refunds
P.share|C.6.4|effective shares,restored shares|Transfer statistics between residual densities without a vanishing gap
P.settle|B.5|inherited measurement|Successful settlement preserves the exact old account and a failure gives a fresh gap
P.guard|C.6.1|trial stop|Bound the accumulated loss of a retired witness along a trial
P.install|C.6.4|ordinary verification,graph return|Turn transferred guards into affordable true assignment loss on the restored table
P.signal|C.6.4|signed exchanges,old-price payment|Derive an absolute lower bound from a relative trigger and small held share
P.nominate|C.6.3|nonneutral placement|Keep alternating weight through modeled grants and test the resulting nominations
P.opposite|C.6.4|recorded interval|A minimum-share refund protects the holder, preserves disagreement and leaves spare density
P.fixed|C.6.3|equal stock,null cutoff|Exclude a positive calibrated exit after fixed placements
P.release|C.6.4|division with fees|Bound the extra shortfall and retained gap after removing fees
P.precision|B.5|all depth choices|Order tolerances so no child gap sets its parent's precision
[progress]
A.cert|C.1.3|single movable piece,dense exchange,terminal exchange|Enumerate sparse matching-covered certificates and compare surviving counts
A.rank|B.4|dense signed exchange,pendant placement|Recognize a loss of rank in the individual heavy incidence graph
A.median|C.4.2|wide exchange|Choose oriented pairs by their excess over endpoint medians
A.simple|C.4.2|flat exchange|Use a nearly flat mate and favor the minority color at a mixed label
A.signs|C.6.7|terminal exchange|Find opposed holders on a path and test both signs of the same pair
B.rank|B.4|dense signed exchange,pendant placement|A rank loss can pay for a deletion too small for a bulk charge
B.range|C.4.2|dense signed exchange|A low-range label allows the flat-mate choice
B.pendant|B.3.4|single movable piece|A nearly constant head permits a direct comparison with a protected reader
B.terminal|C.6.7|funded exchange|At the last level require only a constant certificate reduction
I.certificate|C.1.3|population split,verified step|Certificate counts are monotone through closures and multiplicative over descendant groups
P.certificate|C.1.3|population split|Inject tuples of child certificates by spanning trees after contraction
P.rank|B.4|dense signed exchange,pendant placement|Bound total strict heavy-rank losses even with departed vertices
P.cycle|C.4.1|single movable piece,median triples,intersection path|Build a cycle through two incidences that avoids a third neighbor
P.head|B.3.4|single movable piece|Count candidate heads retained by one certificate using a protected reader
P.flat|C.4.2|flat exchange|Use color connectivity through inherited classes unless heavy rank drops
P.median|C.4.2|median triples|Force a positive median gain in every triple and many oriented candidates
P.path|C.4.2|intersection path|Cancel internal columns along an even path in a common surviving graph
P.half|C.4.2|intersection path|Force small endpoint ranges and both original medians to survive at some pair
P.count|C.4.2|wide exchange|Bound edges in the path-free candidate graph and double-count survivors
P.signs|C.6.7|terminal exchange|Prove the two orders cannot both keep a surviving base matching
[compile]
A.moment|C.1.5|bounded populations,market cells,exceptional refunds|Round prescribed moments by refining fractional cells
A.privateBlock|C.2.1|ordinary rounding|Round in private blocks with public readings only at changes of color
A.represent|C.2.1|ordinary rounding|Split a class when an unrepresented row fails the prefix test
A.restart|C.2.4|low rank|Double the representative budget and designate separated rows at a restart
A.menu|C.2.4|designated restart|Offer two families of extra pieces and assign them by supported matchings
A.cleanup|C.2.4|designated restart|Redistribute unused menu pieces and rematch the base grants
A.prescribe|C.2.4|designated restart|Prepare a supported follow-on division for the largest group
A.exceptional|B.5|exceptional refunds|Round exceptional labels before the remaining low-dimensional rates
A.stat|B.5|high rank,designated restart|Combine recorded prefix tests into a separating statistic
A.options|C.2.3|high rank|Build competing options for opposite-side readers at a mixed label
A.partners|C.2.3|high rank|Adapt the number of opposite partners by doubling up to the available ratio
A.proportional|C.2.3|high rank|Use earliest marks and pool final proportional pieces by side
B.small|B.6|population entry|Bounded populations can round a division directly
B.refine|C.2.1|ordinary rounding|An unrepresented row forces a new ordinary class
B.restart|C.2.4|ordinary rounding|Budget overrun triggers designation and a fresh attempt
B.menu|C.2.4|low rank|A restart requires the extra-family allocation and cleanup
B.high|C.2.4|ordinary rounding|Too many measured classes trigger a large measured split
R.prescribed|C.2.4|designated restart|Compile a prescribed next split on the largest child's reserve
I.margin|C.2.4|rounding,child entry|The planned separation survives physical rounding with the required child accuracy
I.prescribed|C.2.4|next compilation|The designated split passes its stronger margin and minority bound to the child
I.rates|B.5|exceptional refunds,ordinary rounding|The number of exceptional rate labels stays controlled across lifts
P.moment|C.1.5|bounded populations,market cells|Use vertex sparsity and weighted bisection to make moment errors small
P.switch|C.2.1|private blocks|Realize surrogate moments with few color switches
P.privateBlock|C.2.1|ordinary rounding|Charge private refinement and public endpoints within the representative budget
P.restart|C.2.4|low rank|Charge doubling restarts to the designated minority they force
P.menu|C.2.4|designated restart|Preserve a true cross-family separation after cleanup and rematching
P.exceptional|B.5|exceptional refunds|Bound exceptional-label work without an extra depth factor
P.stat|B.5|high rank|Keep many positive agents on both sides of a physical statistic
P.options|C.2.3|high rank|Show each conflicting option forces a guarded deletion and preserves the next round
P.partners|C.2.3|high rank|Charge later partners to prior losses and contract the count-ratio product
[market]
A.market|C.2.2|market entrance,reserve pricing|Compute equal-budget utilities on a measured grid and split costly goods
A.stacks|C.2.2|market entrance|Round the spending allocation into stacks of nearly unit price
A.reserveGrid|C.2.2|reserve pricing|Select starting boundaries and build a small reserve with a priced grid
A.spend|C.2.2|market grants|Choose capped spending deviations and realize fractional boundary cells
A.correct|C.2.2|market continuation|Correct the numerical table and recover supporting prices on the reserve
A.merge|C.2.2|market leftovers|Attach the separate leftover solution by agent to the labels won on the reserve
B.spend|C.2.2|market grants|An extreme utility ratio requires a capped award
R.reserve|C.2.2|market continuation|Solve the smaller reserve with corrected holdings and inherited market prices
R.left|C.2.2|market leftovers|Independently solve the unused cake with fresh holdings
I.grid|B.5|market continuation|Pass an already measured, price-bounded grid supporting the reserve entrance
I.floor|C.2.2|high rank,null comparisons|The market output guarantees every positive winner a minimum gain
P.market|C.2.2|market entrance,reserve pricing|Bound the cost of refining high-price cells through growth of log utilities
P.stacks|C.2.2|market grants|Control stack prices and the row values of purchased goods
P.reserveGrid|C.2.2|reserve pricing|Get a small reserve and enough utility for the spending correction together
P.correct|C.2.2|market continuation|Bound the support error with a quadratic spending correction
P.merge|C.2.2|market leftovers|Add the two solution errors under the winning permutation, including null rows
P.binary|C.2.2|market accuracy|Sum residual errors and costs across both recursive children
P.floor|C.2.2|market grants|Prove the guaranteed positive gain survives terminal approximation
[cost]
A.blocks|C.7|descendant grants,compensating transfers|Order grant passes by the common refinement of all live partitions
A.pool|C.7|descendant grants|Pool private grants and recut their exact modeled quotas before lifting
A.deputy|C.7|compensating transfers|Choose block representatives by their total normalized reading cost
I.endpoints|C.7|all reading passes|Preserve ordered run values and reuse recorded endpoints in each live audience
I.pool|C.7|ancestor audit|A private recut preserves exactly the required modeled values
P.blocks|C.7|launch budget|Bound changes of owner block, endpoint crossings and transfer audiences
P.drift|C.7|ancestor audience|Cap losses per new payment and bound the size of the whole attempt tree
P.launch|B.6|all launches|Fit ancestor readings, price marks and additive search work into a polynomial local allowance
P.bulk|B.6|dense charges|Sum public batches over degree scales and charge capped batches to distinct edges
P.strong|B.6|dense charges|Charge a polynomial certificate drop to a logarithm of the count
P.last|B.6|last-level charges|Bound genuine placements by geometric edge loss and exchanges by certificate loss
P.lastPublic|B.6|last-level charges|Pay for enclosed terminal placements from predecessor public incidences
P.compile|B.5|low rank,high rank,frozen null group|Assign compilation bills to actual minority sizes and closures, including inherited work
P.depart|B.6|real divisions|Charge each minority agent at most once when leaving the phase
P.phases|B.6|global count|Sum squared phase sizes per agent and pay once per comparison
"""


GATES = {
    "fair": "Entire cake allocated exactly envy-free, including null rows and plateaus",
    "legal": "Deterministic finite legal Robertson–Webb execution on every legal reply",
    "budget": "Uniform worst-case O(n³) individual queries, including discarded work",
    "coverage": "All changed cases, dependencies and lemma costs independently checked"
}

def require(ok, message):
    if not ok:
        raise ValueError(message)


def label(x):
    return isinstance(x, str) and bool(x.strip())


def unique(xs, key, empty=False):
    require(isinstance(xs, list) and (empty or xs) and all(label(s) for s in xs)
            and len(set(xs)) == len(xs), f"{key} needs distinct nonblank names")


def check_item(k, row):
    require(label(k) and len(k) >= 3 and k[0] in AXES and k[1] == "."
            and k[2:].isidentifier(), f"Bad item ID {k!r}")
    require(isinstance(row, dict) and set(row) == {"section","ref","text","uses"},
            f"{k} needs section, ref, text, uses")
    require(label(row["section"]) and label(row["ref"]) and label(row["text"]),
            f"Missing section, citation or definition for {k}")
    unique(row["uses"], k)


def read_rows():
    table, section = {}, None
    for line in ROWS.strip().splitlines():
        if not line:
            continue
        if line.startswith("["):
            section = line[1:-1]
            require(section in SECTIONS, f"Unknown section {section}")
            continue
        k, ref, users, description = line.split("|")
        require(k not in table, f"Duplicate baseline ID {k}")
        row = dict(section=section, ref=ref, uses=users.split(","), text=description)
        check_item(k, row)
        table[k] = row
    return table


BASE = read_rows()
SIGNATURE = hashlib.sha256(json.dumps([VERSION, SOURCE, AXES, SECTIONS, BASE],
                                     sort_keys=True).encode()).hexdigest()
# A change in the baseline should stop the example generator rather than silently
# declaring a newly discovered use to have been discharged.
FROZEN = "582df3624e4eb8a6ba472590d5fd76df210418df569fadd021555e451dd800cb"


def tally(table):
    return {d: sum(k[0] == d for k in table) for d in AXES}


def change(title, note, status="conditional"):
    return dict(baseline=SIGNATURE, name=title, note=note, status=status,
                evidence={}, add={}, extend={}, drop={}, claim=[])


def add(c, section, k, uses, description, ref):
    require(k not in c["add"], "Duplicate new ID")
    c["add"][k] = dict(section=section, uses=uses.split(","), text=description, ref=ref)


def drop(c, ids, why, by="", partial=None):
    for k in ids.split():
        require(k not in c["drop"], "Duplicate removal")
        users = BASE[k]["uses"] if partial is None else partial
        c["drop"][k] = dict(uses=users[:], why=why, by=by.split())
        c["claim"].append(k)


def examples():
    require(FROZEN == SIGNATURE, "Baseline changed. Re-audit examples and uses before refreezing.")
    p = change("Fixed pairs of children",
        "Each of at most two trials attempts two children unless interrupted. Either verified pair can win. "
        "This removes early acceptance and weight quotas together. The revised audit must permit this order "
        "for all replies, classify every short prefix as a paid stop and preserve the local launch bound.")
    def sp(k, uses, description):
        add(p, "schedule", k, uses, description, "Two-child proposal §2, adapted to two slots")
    sp("A.fixedratio","scale choice","Choose constant degree ratio D with a logarithmic terminal threshold")
    sp("A.twocalls","slot execution","Complete a pair of children unless a mandatory stop intervenes")
    sp("I.two","ordinary return","An ordinary return retains exactly two intact child calls from one slot")
    sp("P.all","discarded-work bound","Pay for the complete attempt tree with a geometric budget on up to four children")
    sp("P.split","event charges","Divide the bill along retained pairs and stop at each separately paid interruption")
    drop(p,"A.scales","Replace the level-dependent thresholds and terminal-depth rule.","A.fixedratio")
    drop(p,"A.quota I.weight","There is no weight target to pass or test. The caller needs a full pair.","A.twocalls I.two")
    drop(p,"A.early B.early I.memo",
         "Only the final paired test runs. No preliminary payment or cut transcript needs reproducing.",
         "A.pair A.install")
    drop(p,"I.winner P.early","Either verified pair can pay. There is no need to predict the paired outcome in advance.",
         "I.two P.all P.split")
    drop(p,"P.overshoot","A complete ordinary slot has two children by construction.","A.twocalls I.two")
    drop(p,"P.reject P.product","Charge every attempt to its root before distributing the bill.","P.all P.split")

    r = change("One shrinking reserve",
        "Reprice released cake on one growing measured grid. The independent leftover solve disappears, "
        "but the feedback loop introduces new control, state and proofs. This comparison assumes the same "
        "winner guarantees and a compatible query bound in every use of the approximate allocator.")
    def mr(k, uses, description):
        add(r, "market", k, uses, description, "One shrinking residue, seed through termination")
    mr("A.seed","reserve pricing","Choose a fixed seed grid and a nested menu of awards")
    mr("A.trim","award adjustment","Lower a requested award and reprice the remaining market")
    mr("A.append","released goods","Add released goods to the price-bounded grid without splitting old goods")
    mr("B.feedback","award adjustment","A changed award triggers another pass before the corrected recursive call")
    mr("I.nesting","award adjustment","Successive awards for one winner are nested")
    mr("I.immutable","released goods","Previously measured goods retain their identities throughout repricing")
    mr("P.seed","reserve pricing","The seed provides enough utility and permits contraction of the eventual reserve")
    mr("P.monotone","award adjustment","Adding new goods can only increase equilibrium utilities")
    mr("P.terminate","award adjustment","A descending finite award menu reaches consistency")
    mr("P.append","released goods","Amortize grid refinement across all releases by growth in log utilities")
    mr("P.shrink","market accuracy","Sum errors and query costs along a single shrinking chain")
    r["extend"] = {"A.market":["released goods"], "P.market":["released goods"]}
    drop(r,"A.reserveGrid P.reserveGrid","Rebuild the initial reserve from nested choices instead of fixed boundaries.",
         "A.seed I.nesting P.seed")
    drop(r,"A.merge R.left P.merge","Every unused piece enters the same reserve. No independent solution needs merging.",
         "A.trim A.append B.feedback I.immutable P.monotone P.terminate P.append R.reserve")
    drop(r,"P.binary","There is just one recursive result to charge at each step.","P.shrink")
    t = change("Shorten the exposition",
        "Halve the pages, inline two lemmas, rename the state and pack the same promises into a record. "
        "Every construction, decision, child type, promise and argument survives.", "control")
    q = change("Remove one use of rank",
        "Even granting a uniform certificate argument on dense signed exchanges, pendant placement "
        "still invokes the rank rule. This deliberately overclaims retirement to test last-use accounting.", "open")
    drop(q,"A.rank B.rank P.rank","Suppose existing certificate accounting worked on dense signed exchanges.",
         "A.cert P.strong",["dense signed exchange"])
    t2 = change("Skip the early check alone",
        "Keep increasing quotas. If a later, more expensive trial fails and an earlier one wins, the retained "
        "weight need not cover the last attempted quota. I.winner loses its justification. These apparent "
        "savings are ineligible until a replacement proof is supplied.", "open")
    drop(t2,"A.early B.early I.memo P.early",
         "Omit the preliminary comparison. The effect on the last attempted target is unresolved.","A.install")
    return {"pairs":p, "residue":r, "short":t, "rank":q, "skip":t2}


def assess(c):
    require(isinstance(c,dict) and set(c) == set(change("","")), "Use the schema from --export pairs")
    require(c["baseline"] == SIGNATURE, "Mismatched baseline fingerprint")
    require(label(c["name"]) and label(c["note"]), "Supply a proposal name and scope note")
    require(c["status"] in ("open","conditional","control","reviewed"), "Unknown review status")
    for key in ("add","extend","drop","evidence"):
        require(isinstance(c[key],dict), f"{key} must be an object")
    require(set(c["evidence"]) <= set(GATES) and all(label(v) for v in c["evidence"].values()),
            "Use gate IDs and nonempty review citations in evidence")
    missing = [g for g in GATES if g not in c["evidence"]]
    if c["status"] == "reviewed":
        require(not missing, "Missing human review evidence for " + ", ".join(missing))
    table = copy.deepcopy(BASE)
    for k, row in c["add"].items():
        check_item(k, row)
        require(k not in table, f"Already in baseline: {k}. Use extend for another consumer.")
        table[k] = copy.deepcopy(row)
    for k, consumers in c["extend"].items():
        require(k in BASE, f"Can only extend a baseline ID: {k}")
        unique(consumers, k)
        require(not set(consumers).intersection(table[k]["uses"]), f"Existing use for {k}")
        table[k]["uses"].extend(consumers)
    retired, residual = [], {}
    for k, edit in c["drop"].items():
        require(k in BASE, f"No such baseline ID: {k}")
        require(isinstance(edit,dict) and set(edit) == {"uses","why","by"} and label(edit["why"]),
                f"Supply uses, why and by for {k}")
        unique(edit["uses"], k)
        unique(edit["by"], k, empty=True)
        require(set(edit["uses"]) <= set(BASE[k]["uses"]), f"Unknown case for {k}")
        remaining = [u for u in table[k]["uses"] if u not in edit["uses"]]
        if remaining:
            residual[k] = table[k]["uses"] = remaining
        else:
            retired.append(k)
            del table[k]
    for k, edit in c["drop"].items():
        for target in edit["by"]:
            require(target in table and target != k, f"Dead, circular or unknown replacement {target} for {k}")
    unique(c["claim"], "claim", empty=True)
    require(set(c["claim"]) <= set(BASE), "Unknown claimed retirement")
    blocked = {k:table[k]["uses"] for k in c["claim"] if k in table}
    before, after = tally(BASE), tally(table)
    delta = {d:after[d]-before[d] for d in AXES}
    out, inc = tally(retired), tally(c["add"])
    if not retired and not c["add"]:
        relation = "Unchanged counts"
    elif not any(delta.values()):
        relation = "Equal counts, different items"
    elif max(delta.values()) <= 0:
        relation = "Pareto improvement"
    elif min(delta.values()) >= 0:
        relation = "Pareto regression"
    else:
        relation = "Tradeoff"
    # Adversarial reweighting. The ratio is a sensitivity test, never a gate.
    ratios = [Fraction(out[d],inc[d]) for d in AXES if inc[d]]
    limit = None
    if relation == "Pareto improvement" and not blocked and c["status"] in ("conditional","reviewed"):
        limit = str(min(ratios)) if ratios else "infinity"
    if blocked:
        verdict = "Retirement blocked"
    elif c["status"] == "reviewed":
        verdict = "Human review recorded"
    elif c["status"] == "control":
        verdict = "Control only"
    elif c["status"] == "open":
        verdict = "Unresolved"
    else:
        verdict = "Conditional estimate"
    return dict(before=before, after=after, delta=delta, retired=retired, residual=residual,
                blocked=blocked, removed=out, introduced=inc, missing=missing, relation=relation,
                limit=limit, verdict=verdict, eligible=c["status"] == "reviewed" and not blocked
                and relation == "Pareto improvement")


def bundle():
    return dict(version=VERSION, signature=SIGNATURE, source=SOURCE, note=SOURCE_NOTE,
                axes=AXES, sections=SECTIONS, gates=GATES, base=BASE, counts=tally(BASE),
                demos={k:dict(change=c, result=assess(c)) for k,c in examples().items()})


def show(c, details=False):
    r = assess(c)
    print(c["name"], "·", r["verdict"], "· raw counts ·", r["relation"])
    print("  " + "  ".join(f'{k} {d:+d}' for k,d in r["delta"].items()) +
          f'   (retired {len(r["retired"])}, added {len(c["add"])})')
    if r["limit"]:
        print("  Break-even factor", r["limit"])
    if r["residual"]:
        print("  Surviving uses",json.dumps(r["residual"],ensure_ascii=False))
    if r["blocked"]:
        print("  Claims blocked", ", ".join(r["blocked"]))
    if details:
        print(" ", c["note"])
        print("  Retired", ", ".join(r["retired"]) or "none")
        print("  New", ", ".join(c["add"]) or "none")
        print("  Human evidence absent for", ", ".join(r["missing"]) or "none")
        print("  Eligible on reported evidence and counts only",r["eligible"])
        print("  Evidence is a human assertion. No mathematical claim is checked.")
    print()


def distinct_keys(pairs):
    result = {}
    for k,v in pairs:
        require(k not in result, f"Duplicate JSON key {k}")
        result[k] = v
    return result


def tests():
    ex = examples()
    require(list(tally(BASE).values()) == [71,42,5,29,81], "Unexpected inventory size")
    require(sum(len(row["uses"]) for row in BASE.values()) == 330, "Unexpected uses")
    for name, vector in (("pairs",[-1,-1,0,-2,-2]),("residue",[1,1,-1,2,2]),
                         ("short",[0]*5),("rank",[0]*5),("skip",[-1,-1,0,-1,-1])):
        result = assess(json.loads(json.dumps(ex[name]),object_pairs_hook=distinct_keys))
        require(list(result["delta"].values()) == vector, f"Unexpected delta {name}")
        require(not result["eligible"], "Examples must never be approved")
    require(assess(ex["pairs"])["limit"] == "3/2", "Wrong break-even factor")
    require(assess(ex["skip"])["limit"] is None, "Unresolved removal has no robustness guarantee")
    require(assess(ex["residue"])["relation"] == "Tradeoff", "Hidden tradeoff")
    require(len(assess(ex["rank"])["blocked"]) == 3, "One last use must block a claim")
    c = copy.deepcopy(ex["pairs"])
    c["extend"]["I.memo"] = ["rare recheck"]
    require(assess(c)["blocked"] == {"I.memo":["rare recheck"]}, "Missed a new use")
    c = copy.deepcopy(ex["pairs"])
    c["status"] = "reviewed"
    c["evidence"] = {k:"fixture only" for k in GATES}
    require(assess(c)["eligible"], "Review handling")
    c["drop"]["P.product"]["by"] = []
    require(assess(c)["eligible"], "Direct discharge with written reason should be possible")
    def invalid(fn):
        try:
            fn()
        except ValueError:
            return
        raise AssertionError("Malformed input was accepted")
    for field,value in (("baseline","other"), ("status","reviewed"), ("claim",["X"]),
                        ("extend",{"A.pair":["trial setup"]}), ("add",{"A.pair":BASE["A.pair"]}),
                        ("drop",{"A.bad":{"why":"new","by":[],"uses":["u"]}})):
        invalid(lambda:assess(dict(ex["pairs"],**{field:value})))
    for field,value in (("by",["P.reject"]), ("by",["A.fake"]), ("uses",["new"]), ("why","")):
        c = copy.deepcopy(ex["pairs"])
        c["drop"]["A.early"][field] = value
        invalid(lambda:assess(c))
    invalid(lambda:json.loads('{"a":1,"a":2}',object_pairs_hook=distinct_keys))
    print("Passed baseline, round trips, five deltas, last-use, replacement, sensitivity and gate checks.")


def main():
    parser = argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    actions = parser.add_mutually_exclusive_group()
    actions.add_argument("--inventory",action="store_true")
    actions.add_argument("--test",action="store_true")
    actions.add_argument("--export",choices=["baseline","blank","pairs","residue","rank","skip","short","all"])
    actions.add_argument("proposal",nargs="?",type=Path)
    args = parser.parse_args()
    try:
        if args.test:
            tests()
        elif args.export:
            doc = bundle()
            if args.export == "baseline":
                doc.pop("demos")
            elif args.export == "blank":
                doc = change("Proposed change","Scope and dependencies","open")
            elif args.export != "all":
                doc = doc["demos"][args.export]["change"]
            print(json.dumps(doc,indent=2,ensure_ascii=False))
        elif args.inventory:
            print("id\tsection\tanchor\tactive uses\tdefinition")
            for k,r in BASE.items():
                print(k,r["section"],r["ref"]," / ".join(r["uses"]),r["text"],sep="\t")
        elif args.proposal:
            show(json.loads(args.proposal.read_text(encoding="utf-8"),object_pairs_hook=distinct_keys),True)
        else:
            print(VERSION, SIGNATURE[:12])
            print(SOURCE_NOTE)
            print("Baseline",", ".join(f"{k} {AXES[k][0]} {v}" for k,v in tally(BASE).items()))
            print("Deltas = proposed minus current. Negative means fewer. No example is certified.\n")
            for c in examples().values():
                show(c)
    except (OSError, ValueError, TypeError, KeyError) as e:
        parser.error(str(e))


if __name__ == "__main__":
    main()
