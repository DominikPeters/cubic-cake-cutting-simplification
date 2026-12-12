"""Rebuild the three class handouts with Python and ReportLab."""
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import letter

page = Canvas(str(Path(__file__).with_suffix(".pdf")), pagesize=letter, invariant=True)
page.setTitle("Who gets the trimmings?")
page.setAuthor("Cubic cake cutting research notes")
H = letter[1]
ink, teal, ochre, slate = "#142D3B", "#006557", "#9C4824", "#455965"
line, pale, mint, peach = "#C4D3D7", "#F1F5F5", "#CBE9DF", "#FFE4C8"
bold, regular, serif = "Helvetica-Bold", "Helvetica", "Times-Bold"


def text(x, top, label, size=11, face=regular, color=ink, align="left"):
    page.setFillColor(HexColor(color))
    page.setFont(face, size)
    fn = {"left": page.drawString, "center": page.drawCentredString,
          "right": page.drawRightString}[align]
    w = page.stringWidth(label, face, size)
    assert w <= (573-x if align == "left" else x-39 if align == "right" else
                 2*min(x-39, 573-x)), (label, w, top)
    fn(x, H-top, label)


def body(top, lines, step=14.6, size=11):
    for i, label in enumerate(lines):
        text(43, top+i*step, label, size)


def rule(x, top, end, bottom, shade=line, width=.7):
    page.setLineWidth(width)
    page.setStrokeColor(HexColor(shade))
    page.line(x, H-top, end, H-bottom)


def box(x, top, w, h, shade):
    page.setFillColor(HexColor(shade))
    page.rect(x, H-top-h, w, h, stroke=0, fill=1)


def section(y, number, name):
    text(43, y-1, number, 12, bold, teal)
    text(69, y, name, 17, serif)


text(43, 36, "FAIR DIVISION    /    A CLASSROOM EXAMPLE", 9, bold, teal)
text(569, 36, "EXACT ENVY-FREE CAKE CUTTING", 9, bold, slate, "right")
rule(43, 45, 569, 45, teal, 1)
text(42, 78, "Who gets the trimmings?", 31, serif)
body(101, [
    "Alice and Ben can value the cake however they like. Everyone else agrees with the cutter,",
    "who is one of them. Can we give away all the cake so nobody prefers anyone else's share?"
], 15, 11.6)

section(149, "1", "Keep the longer of two offers")
body(169, [
    "The cutter makes one equal piece per person. If Alice and Ben can take different favorites,",
    "let them, and give the others one piece each. Otherwise they want the same piece. Each marks",
    "where to cut it from the left so the part kept is worth as much as their best other piece."
])
box(43, 229, 330, 23, mint)
box(373, 229, 196, 23, peach)
rule(241, 224, 241, 255, teal, 1)
rule(373, 224, 373, 255, ochre, 1.4)
text(241, 219, "Alice's mark", 9.5, bold, teal, "center")
text(373, 219, "Ben's mark", 9.5, bold, ochre, "center")
text(135, 244, "Keep for Alice", 10.5, bold, teal, "center")
text(471, 244, "Set aside", 10.5, bold, ochre, "center")
body(270, [
    "Here Ben marks farther right. He takes his favorite other piece. Alice gets the part up to Ben's",
    "mark, worth at least her own target. Everyone else gets a whole piece. All have a favorite.",
    "Run the same rule once more on the part set aside. Stop if everything has been given out."
])

section(331, "2", "If Alice got both trimmed pieces, switch one round")
body(351, [
    "For each round, ask Alice how much more she likes the trimmed piece than her best whole",
    "alternative. Give Ben the trimmed piece in the round with the smaller gap. Let Alice pick her",
    "own best whole alternative. The other people can take the remaining whole pieces in any order."
])
text(43, 403, "FOUR PEOPLE", 9.5, bold, teal)
text(132, 403, "Alice's values after trimming, with Ben's favorite whole piece marked by a star.", 10, regular, slate)
box(43, 412, 526, 23, ink)
box(43, 459, 526, 24, pale)
positions = [76, 158, 238, 327, 407, 507]
for x, name in zip(positions, ["Round", "Trimmed", "Whole B", "Whole C", "Whole D", "Alice's gap"]):
    text(x, 427, name, 10, bold, "#FFFFFF", "center")
for row, values in enumerate([["1", "6", "4*", "2", "0", "6 - 4 = 2"],
                              ["2", "4", "1*", "3", "0", "4 - 3 = 1"]]):
    for i, (x, label) in enumerate(zip(positions, values)):
        chosen = i == (1, 3)[row]
        text(x, 451+24*row, label, 11.5, bold if chosen or i == 5 else regular,
             teal if chosen else ochre if i == 5 else ink, "center")
rule(43, 483, 569, 483)
body(501, [
    "Switch round 2. Alice gets 6 + 3 = 9 and values Ben's pieces at 4 + 4 = 8. Simply swapping",
    "their second pieces would give Alice 6 + 1 = 7. She would envy Ben."
])
text(43, 539, "Why it works", 11.5, bold, teal)
text(125, 539, "Alice's lead in the unchanged round covers her loss in the switched round.", 11)
body(554, [
    "Ben still has a favorite twice. Alice beats or ties everyone except Ben in each round.",
    "If Ben got both trims, reverse the names. If they each got one, keep both choices."
])

section(601, "3", "Alice makes two parts she values equally. Ben chooses.")
body(622, [
    "Each now has exactly one trimmed piece. By the cutter's measure, each trails a person who",
    "got two whole pieces by the size of the scrap left in their trimmed round. The last scrap fits",
    "inside either gap, because it came from the first scrap. Even giving it all to one of them would",
    "be safe for the cutters. Cut and choose makes the division safe for Alice and Ben too."
])
box(43, 687, 526, 52, pale)
text(55, 705, "Ties and zero values", 10.3, bold, teal)
text(166, 705, "Try distinct favorites first. Break equal marks either way.", 10.3)
text(55, 721, "If the cutter sees no value in what remains, go straight to cut and choose on that cake.", 10.3)
rule(43, 754, 569, 754)
text(43, 770, "Two rounds at most, with a linear number of value questions and cuts.", 9.5, bold, slate)
text(569, 770, "1 / 3", 9.5, bold, slate, "right")
page.showPage()


def new_sheet(label, title):
    text(43, 36, "FAIR DIVISION    /    THREE GROUPS", 9, bold, teal)
    text(569, 36, label, 9, bold, slate, "right")
    rule(43, 45, 569, 45, teal, 1)
    text(42, 78, title, 28, serif)


def finish_sheet(label, index):
    rule(43, 754, 569, 754)
    text(43, 770, label, 9.5, bold, slate)
    text(569, 770, str(index)+" / 3", 9.5, bold, slate, "right")
    page.showPage()


new_sheet("WORKED EXERCISE", "How do you leave exactly two pieces?")
body(101, [
    "There are three groups. Members of a group agree on every piece. The groups can differ",
    "completely. In this example each group has two people. The cutters divide the cake into six",
    "pieces they value equally. How can the other two groups choose without envy?"
], 15, 11.6)
section(164, "1", "Try these six pieces")
body(183, ["Assume uniform density within each piece. A trim removes cake from the right end."])
box(43, 199, 526, 23, ink)
box(43, 244, 526, 22, pale)
positions = [189, 255, 321, 387, 453, 519]
text(54, 214, "Whole piece", 10.5, bold, "#FFFFFF")
for i, x in enumerate(positions):
    text(x, 214, str(i+1), 10.5, bold, "#FFFFFF", "center")
for row, values in enumerate(([1]*6, [10, 8, 2, 1, 1, 0], [12, 1, 0, 7, 6, 0])):
    shade = (ink, teal, ochre)[row]
    text(54, 237+row*22, ["Cutters", "Group A", "Group B"][row], 11, bold, shade)
    for x, v in zip(positions, values):
        text(x, 237+row*22, str(v), 11, bold, shade, "center")
rule(43, 288, 569, 288)
body(308, [
    "Group A tries to make its top pieces equally good. Group B then chooses its two favorites.",
    "How many of the tied pieces will be left for A?"
])
text(43, 348, "Try two.", 11, bold, teal)
text(95, 348, "A trims piece 1 to match piece 2 at 8. B now values piece 1 at 9.6 and takes", 11)
text(43, 363, "pieces 1 and 4. Only one of the tied pieces is left for A.", 11)
text(43, 386, "Try three.", 11, bold, teal)
text(101, 386, "A trims pieces 1 and 2 to match piece 3 at 2. B now values piece 1 at 2.4", 11)
text(43, 401, "and takes pieces 4 and 5. All three of the tied pieces are left for A.", 11)
section(436, "2", "Ask B where the choice changes")
body(456, [
    "What would make B willing to leave piece 1 behind? Its alternative is piece 5, worth 6.",
    "Ask B to mark 6 on piece 1. The mark is halfway across. A values that part at 5."
])
box(43, 487, 263, 22, mint)
box(306, 487, 263, 22, pale)
rule(306, 483, 306, 513, teal, 1.3)
text(174, 502, "Piece 1 kept    /    A sees 5, B sees 6", 10.4, bold, teal, "center")
text(437, 502, "Set aside", 10.4, bold, slate, "center")
body(530, [
    "Give A parts of pieces 1 and 2 worth 5 each to A. Give B parts of pieces 4 and 5 worth 6",
    "each to B. The cutters take pieces 3 and 6 whole. Check that nobody prefers another award."
])
section(581, "3", "What did the cutters gain?")
body(602, [
    "To each cutter, the holder of piece 1 trails by half a piece. The holder of piece 2 trails by",
    "three eighths. The cutters could tolerate giving back each person's own trimmings.",
    "They cannot yet give either person all the scraps. That is the next goal."
])
box(43, 664, 526, 72, pale)
text(55, 684, "For larger groups", 11, bold, teal)
body_lines = [
    "Try successive numbers of tied pieces. If the count jumps, use B's last outside choice",
    "to mark the contested pieces. Give B the required marks cheapest to A. The next mark",
    "sets the common value for A. The full proof handles ties and zero values."
]
for i, label in enumerate(body_lines):
    text(55, 700+14*i, label, 10.2)
finish_sheet("The marks are tentative. Keep only the cuts needed for the final awards.", 2)

new_sheet("PROOF OUTLINE", "One comparison changes the order")
body(100, [
    "Start with a largest group cutting. Repeat the exercise on the scraps. Here is how to turn",
    "those partial awards into a complete division, even when the groups have different sizes."
], 15, 11.6)
section(149, "1", "Build one safe comparison")
body(169, [
    "Each round, find the biggest trim by the cutters' measure. Within the group getting the",
    "corresponding piece, give it to someone new. This is safe because the group sees all its",
    "awards as tied. Eventually one group has had a turn for every member."
])
body(224, [
    "With k people, the biggest trim was at least a 1/k fraction of that round's scraps. Each",
    "member of the covered group now trails the cutters by at least 1/k of the current scraps.",
    "Keep going until the scraps shrink by that factor. At least a third goes to the cutters in",
    "each round. Now even all the remaining cake could go to anyone in the covered group."
])
box(43, 286, 526, 36, mint)
text(55, 308, "Call the cutters B and the covered group A. From here on B can ignore A.", 11, bold, teal)
section(352, "2", "Let the third group cut")
body(372, [
    "Group C makes k equal pieces. Group A picks first, then B, then C takes what is left. Each",
    "group picks one piece per member and trims its choices to the least of their values to that",
    "group. Only B might prefer a piece already taken, and that comparison is safe."
])
box(43, 420, 253, 44, mint)
box(306, 420, 263, 44, peach)
text(169, 437, "U    /    The scraps from A", 11.1, bold, teal, "center")
text(169, 454, "Try splitting U equally within A.", 10.1, regular, ink, "center")
text(437, 437, "W    /    The scraps from B", 11.1, bold, ochre, "center")
text(437, 454, "Try dividing W fairly between B and C.", 10.1, regular, ink, "center")
body(486, [
    "First ask C whether all of U is worth at most one person's average share of W among B",
    "and C. Then ask A whether all of W is worth at most one person's average share of U in A.",
    "If both say yes, carry out the two divisions above. These checks cover all comparisons."
])
section(552, "3", "If someone says no, record a new lead")
body(572, [
    "If C says no, a substantial part of the scraps in C's eyes came from A. Give A's piece with",
    "the largest such loss to the next member of A. If only A says no, use the same rule for",
    "B's pieces in A's eyes. Combine the scraps and repeat. Each failure also shrinks the cake",
    "in the eyes of the group that said no. The full proof bounds the number of rounds."
])
body(642, [
    "If C can ignore A, both B and C can. Give the rest to A, divided equally. If A can ignore",
    "B, they can ignore each other. Keep the same order and use step 1 with C as cutter.",
    "C now gets at least 1/k each round. The group C can then ignore can take the rest."
])
box(43, 694, 526, 43, pale)
text(55, 711, "Two groups alone", 10.4, bold, teal)
text(154, 711, "Let the larger group cut, and let the smaller one choose and trim.", 10.4)
text(55, 727, "Use step 1 until the cutters can give the entire remainder to the smaller group.", 10.4)
finish_sheet("For the precise counts, see the three-group proof accompanying this handout.", 3)
page.save()
