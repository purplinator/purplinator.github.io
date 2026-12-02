# Lab report format: reference notes

Source of truth for the Lab Help pages about how a lab is turned in. Written down from
Saxon's description on 2026-10-11, plus what the Lab 4 and Lab 5 templates in `files/`
show. Quarto does not render anything in an underscore folder, so this file is notes only.
Facts first; suggestions and the page plan are kept separate at the end.

## Setting

- Intro physics lab (TCU "P1"), groups of three (sometimes two). Each student takes one job for
  the lab: **QPD** (Question, Procedure, Diagram), **UDA** (Uncertainty, Data, Analysis) or
  **CON** (Conclusion). Every lab has the three parts. Lab 9 additionally opens with a theory
  / pre-QPD session that takes the whole first class period; the three-part lab is the second.
- Each job writes on its own personal whiteboard, roughly 0.75 m by 0.5 m (landscape, 3:2).
  The board is photographed and the photo pasted into that lab's Word report template.
- Report template (one `.docx` per lab): name, partners, section; then one table per job
  with placeholder text saying which images go where.
  - QPD table: photo of the QPD board; annotated photo of the physical setup (text boxes
    and arrows labelling the measurable quantities); where the lab uses a sensor, a
    screenshot of the sensor graph with the recorded values highlighted.
  - UDA table: screenshot of the completed data table *with the uncertainty rows filled
    in*; screenshot of the graph with every data set and every best-fit function; photo of
    the UDA board (derivation and sample calculations).
  - CON table: photo of the CON board.
- Submission policy (confirmed 2026-10-11): regular labs, each student turns in only the part
  they worked on; in a group of two, one does QPD, one does UDA, both write CON and each turns
  in their part plus CON. Major labs (5 and 9): every student turns in every part, and the
  grade depends on the partners' work too.
- Excel analysis template (one `.xlsx` per lab): yellow cells are raw data to type in,
  light blue cells are equations to enter, row 35 is the mean, row 36 `abs unc, δa`, row 37
  `rel unc, δr`. Lab 4's sheet has no highlighting at all. The uncertainty page covers how
  to fill those rows.

## Rules that apply to every job

- Header at the top of the board: the student's name and the job label (QPD, UDA or CON).
- Units on every number, every variable definition, every axis. This is the most common
  thing students forget and the most common deduction.
- The conclusion is written as a paragraph, not as a list of answers.

## QPD: Question, Procedure, Diagram

1. **Header** (name, "QPD") at the top.
2. **Question**, written as a title directly under the header. It always has the form
   "What is the relationship between *x* and *y*?", where *x* and *y* are the physical
   quantities in words, not letters: "the height of the launcher and the distance the ball
   bearing travels", not "*h* and *d*".
3. **Procedure**, taking most of the board. Step-by-step, written so that someone who knows
   nothing about the lab could do it, and stating exactly which variables are measured and
   recorded and in what units.
4. **Annotated diagram.** Usually a photo of the setup annotated in Word with arrows and
   labels for the measurable quantities (positions, distances, angles). Some students draw
   the diagram instead, on a split board or a second board, either in place of the photo or
   as well as it.

## UDA: Uncertainty, Data, Analysis

Most of this job happens in Excel, not on the board:

- Enter the data, complete every calculated column, fill both uncertainty rows for every
  column, make the graphs.
- Nearly every lab ends with a linearized graph carrying a trendline with its equation
  displayed, even when the relationship under test is not linear. When the relationship is
  linear, the relationship graph and the linearized graph are the same graph.

On the board:

1. **Header** (name, "UDA").
2. **Derivation** of the setup mathematics: whatever gets from the physics to the quantity
   being graphed. Sometimes a free-body diagram followed by the force equations and the
   resulting relationship; sometimes a shorter derivation.
3. **Sample calculation for every calculated column** in the sheet. Pick a real cell, write
   the measured values that feed it with their units, show the arithmetic, one or two lines
   per column.

## CON: Conclusion

The instructions for the conclusion are handed out as a numbered list of four or five
questions. Each question gets exactly one sentence, in order, and the sentences form one
paragraph on the board under the header (name, "CON").

1. **The answer to the lab question**, in the form of the QPD question: "The relationship
   between *x* and *y* is [linear / quadratic / a power law of order *n* / polynomial /
   exponential / ...]."
2. **The trendline equation(s)**, with the generic *y = mx + b* rewritten in the lab's own
   symbols and units. Static friction against normal force, for example, is
   *f*<sub>s</sub> = (0.314) *f*<sub>N</sub>, and the coefficient is unitless. Give the
   equation of the relationship graph and of the linearized graph (identical when the
   relationship is linear). When there are several data sets, give every equation: Labs 4
   and 5 had two surface combinations, static and kinetic, so four trendlines.
3. **The result(s)**, with units and context: "The coefficient of static friction between
   cork and poplar is 0.314." All of them when there are several (four coefficients in the
   friction labs, two significant figures in Lab 4's instructions).
4. **Wild card** (not every lab, usually after sentence 3): a quantitative observation the
   instructions ask for, such as "the coefficient of static friction is larger than the
   coefficient of kinetic friction", or "surface combination 1 has the larger coefficients".
5. **The comparison**, usually a percent difference against a known or nominal value;
   sometimes against another measurement or the class mean.

Formulas from the Lab Professor's primer: percent error = 100 % × (M − T) / T against a
true value T; percent difference = 200 % × (M₁ − M₂) / (M₁ + M₂) between two measurements.

## Labs seen so far

- **Lab 4, friction with a force sensor on a flat surface.** Sheet columns: added mass
  M<sub>bars</sub> (given), M<sub>TOTAL</sub> = M<sub>bars</sub> + M<sub>box</sub>,
  F<sub>N</sub> = M<sub>TOTAL</sub> × 9.81, f<sub>s-max</sub> and f<sub>K</sub> read from the
  force-versus-time graph with Statistics boxes. Two surface combinations, 15 trials each.
  Graph: four data sets with four best-fit lines. Conclusion asks for: the relationship in
  words; the four equations in physics symbols; the four coefficients (two significant
  figures) with the surfaces named; static versus kinetic and surface 1 versus surface 2.
- **Lab 5, friction on an incline.** Sheet columns: M<sub>add'l</sub> (given),
  M<sub>TOT</sub>, θ<sub>MAX</sub> in degrees (measured, the angle at which the block starts
  to slip), *a* in m/s² (measured, slope of a *v*–*t* graph in Graphical Analysis),
  F<sub>N</sub> = M<sub>TOT</sub> × 9.81 × cos θ, f<sub>s-max</sub> = M<sub>TOT</sub> × 9.81 ×
  sin θ, f<sub>K</sub> = M<sub>TOT</sub> × 9.81 × sin θ − M<sub>TOT</sub> × *a*. Same
  four-trendline conclusion as Lab 4. The UDA board also needs the derivation of those
  force relationships.
- Source files, ignored by git: `files/26 P1 Lab 4 Analysis Template.xlsx`,
  `files/26 P1 Lab 5 Analysis Template.xlsx`, the two `Report Template.docx` files, and
  `files/Lab Uncertainty Analysis primer1.docx`.

- **Lab 6, the spring constant two ways** (files are the 2025 versions, "25 P1 Lab 6"). Part 1,
  lowering: hang mass M (g) on the spring, lower gently to equilibrium, record y<sub>i</sub> and
  y<sub>f</sub> (cm); Δy (m) = (y<sub>f</sub> − y<sub>i</sub>)/100, F<sub>spring</sub> (N) =
  (M/1000)·9.81; seven rows; graph F<sub>spring</sub> against Δy, linear trendline, slope = k.
  Part 2, dropping: release from the unstretched position, record the lowest point; y<sub>i</sub>,
  y<sub>f</sub> (cm), M (kg), three trials per mass; Δy (m); graph Δy against M, linear; from
  energy, Δy = (2g/k) M, so k = 2g/slope. UDA board: derive F<sub>s</sub> = mg on the left, three
  sample calculations on the right (Δy, F<sub>s</sub>, and k from the second slope). CON: (1) both
  relationships in words, (2) the two equations, (3) both k values, (4) percent difference
  between them, with the lab's own formula %diff = (k₂ − k₁)/k₁. Regular lab (own section only).
- **Whiteboard conventions seen in the example photos** (`files/Lab_Whiteboard_Examples/`,
  ignored by git because real names are visible): job label top left, names top right, a rule
  under the header; the QPD question as a title under a second rule; the UDA board split
  vertically, free-body diagram and derivation on the left, sample calculations on the right.
  Lab 4's CON questions as handed out: relationship between F<sub>N</sub> and friction (both
  f<sub>s</sub> and f<sub>k</sub>); the two static and two kinetic trendlines in physical
  variables; the four coefficients; static or kinetic greater in general; which surface combo
  had the larger coefficients. Lab 4's UDA requirements: data table and four trendlines on one
  graph with the combos labelled; FBD with F<sub>N</sub>, F<sub>g</sub>, f<sub>k,s</sub>,
  F<sub>T</sub>; derive F<sub>N</sub> and f<sub>k,s</sub> from it; example calculation for
  F<sub>N</sub>.

- **Lab 7, impulse and momentum** (2026 files, `26 P1 Lab 7 Momentous analysis template.xlsx` and
  `26 P1 Lab 7 Report template.docx`, added 2026-10-19). Regular lab, but the report says in capitals that
  EVERYONE submits a TWO-PARAGRAPH CON. Part A "Bumper Cart" (sheet: "Impulse-momentum analysis"):
  M<sub>CART</sub> typed into D2, ± 0.001 kg; ten rows of v<sub>init</sub>, v<sub>finl</sub> (m/s, δa 0.01
  given), Impulse (N·s, δa 0.001 given), Dv (m/s, student formula, its δa cell is green); KI = 0.5·M·v<sub>init</sub>²
  and KF = 0.5·M·v<sub>finl</sub>² with a formula in row 4 only (fill down), their own mean/δa/δr cells
  labelled in column N, and a note to add decimal places. Mean row uses −AVERAGE for the negative columns;
  note under v<sub>finl</sub>, Impulse and Dv: "ALL of these should ALL be negative". Graph slots:
  "Velocity Change vs Impulse" (slope → cart mass, CON paragraph 1) and "KINETIC ENERGY comparison"
  KF vs KI (slope vs 1, CON paragraph 2, classify the interaction). Part B "Interaction types analysis":
  M<sub>bar</sub>, M<sub>BLU</sub>, M<sub>YEL</sub> typed into row 19, ± 0.001 kg; nine rows, Bouncy /
  Sticky / Explodey × three mass placements, M<sub>A</sub> = M<sub>YEL</sub> and M<sub>B</sub> = M<sub>BLU</sub>
  with the bar on B in the first row of each trio, on A in the second, on neither in the third (built by
  formula); columns Vi-A, Vf-A, MB, Vf-B (no Vi-B, B starts at rest), DpA and DpB (student formulas),
  KI-A, KF-A, KF-B (KF-B formula in row 22 only), DKA = KF-A − KI-A, DKB = KF-B in column S for the bouncy
  rows and column T for sticky/explodey, and "Bigger Mass: A or B?" in U. Sign notes: Vi-A positive, Vf-A
  mixed, Vf-B positive, DpA negative, DpB positive. Uncertainty colour code: light green inputs (M<sub>A</sub>,
  Vi-A, Vf-A) dictate the dark green DpA cells, light blue (M<sub>B</sub>, Vf-B) dictate DpB ("dark determined
  by light", "green dictates green"); the velocity δa cells are blank in Part B. Graph slot "Momentum Change"
  DpB vs DpA (slope vs −1) plus a pre-built scatter "Kinetic energy Comparison BOUNCY ONLY" (S22:S24 against
  R22:R24, no trendline). Report: two QPD slots (board, annotated setup photo, Graphical Analysis screenshot
  showing where the velocities and, in Part 1, the impulse were read), two UDA slots (table-and-graph
  screenshot; board with THREE calculations for Part 1, Dv, DK and the mass from the slope, FOUR for Part 2,
  Dp and DK for each cart). CON paragraph 1, momentum: (1) relationships in words, (2) the two equations,
  (3) cart mass and the slope compared with −1.00, (4) percent difference M<sub>EXP</sub> vs M<sub>THEO</sub>
  and percent change 1 − |slope|. Paragraph 2, kinetic energy: KF vs KI slope vs 1.00 to classify the wall
  bounce, percent = 1 − slope, and for Part 2 "how kinetic energy change varied BY MASS for the three
  different types of interactions – there are TWO different answers". Page: `lab-guides/07-impulse-momentum.qmd`.

- **Lab 8, balanced and unbalanced torque** (2025 files, `25 P1 Lab 8 Rotation 1 Template.docx` and
  `25 P1 Lab 8 Template.xlsx`, added 2026-10-25). Regular lab. Greek letters in both files are typed in Symbol
  font (q = θ, Dt = Δt, w = ω, a = α). No charts in the sheet. Part 1 "Balanced Torque": seven rows of
  r<sub>b</sub> (m) and F<sub>T</sub> (N), both yellow (typed), with their δa cells yellow too; 1/r<sub>b</sub>
  (1/m) and every mean/δa/δr cell light green and empty (student formulas). Report wants TWO graphs and a UDA
  board with one 1/r sample and the calculation of the unknown pipe radius r<sub>a</sub> "based on the balanced
  torque and the known tension force (F<sub>T</sub> = M<sub>H</sub>g) in the string". The sheet has no cell for
  M<sub>H</sub> or the measured pipe radius. Part 2 "Constant Net Torque" (report: "Unbalanced Torque"):
  seventeen yellow "EDIT time (s)" cells in A17, A19, ..., A49, alternating rows. Mark rows hold t = cumulative
  (B17 = A17−A17, B19 = D18+B17) and θ (C17 = 0, C19 = C17+E18). Interval rows hold Δt = A19−A17, Δθ = `=PI()` in
  a yellow cell, ω = Δθ/Δt, t<sub>MID</sub> = (B19+B17)/2. Formulas exist in rows 17 to 19 only, light blue,
  grey = unused. Means given for t and θ only (B50, C50); δa given as 0.01 for t (B51) and Δt (D51), the rest
  blank. Report: one graph (ω vs t<sub>MID</sub>, linear, slope = α) and a UDA board with one sample each of θ,
  Δt, ω, t<sub>MID</sub>, comparing α with "the acceleration value deduced from your θ-t graph". CON, one
  paragraph: (1) both relationships in words, (2) the two equations, (3) the balancing torque and r<sub>a</sub>,
  then α, (4) %diff = (r<sub>exp</sub> − r<sub>act</sub>)/r<sub>act</sub> and the two values of α. Page:
  `lab-guides/08-torque-rotation.qmd`. The page assumes the apparatus (a hanging mass M<sub>H</sub> on a string
  around the pipe, balanced by F<sub>T</sub> at r<sub>b</sub>, then let go for Part 2) and calls the turning
  part "the rotor".

- **Lab 9, rotational dynamics** (2026 files, `26 P1 09A Rotational Dynamics Setup.docx`,
  `26 P1 09B Rotational Dynamics Performance.docx` and `26 P1 09 RotDyn Analysis Template.xlsx`, added
  2026-11-04). Major lab: everyone turns in everything. Two class periods, one report each.
  **From the files.** 09A Setup: two preQPD theory whiteboards ("will fill two whiteboards"), one QPD board
  with a procedure in TWO PARTS kept distinct, an annotated setup photo labelling r<sub>H</sub>, R<sub>T</sub>,
  m<sub>H</sub>, M<sub>T</sub>, the force sensor and the rotational motion sensor, and a Graphical Analysis
  screenshot of ONE trial evaluated for average force and rotational acceleration during descent. 09B
  Performance: Excel data table; UDA board with a torque calculation for each of the 15 trials, the constant
  from the slope of the second graph, possibly one more sample calculation depending on the group's variable,
  and the T-bar-only inertia from the final graph; graph 1 with five torque vs rotational acceleration data
  sets and their fits; graph 2, I vs the group's variable, linearized. CON: (a) the functional relationship,
  (b) the equation in physical symbols with units on slope and intercept, (c) one constant from the slope
  against its measured value as a percent difference, (d) the T-bar-only inertia against last week's
  I<sub>0</sub> as a percent difference. Sheet: constants M<sub>T</sub> (± 0.001 kg), R<sub>T</sub>
  (± 0.001 m) and r<sub>h</sub> = 0.021 m (± 0.0001 m), "Choose EITHER MT or RT as Ind Var, record other
  two". Columns m<sub>H</sub> (kg), F<sub>T</sub> (N), "a" (rad/s², means α), τ<sub>T</sub> = F<sub>T</sub>
  r<sub>h</sub> (m·N, formula in E8 only), M<sub>T</sub> or R<sub>T</sub>, an empty merged column G with no
  header, and I<sub>TOT</sub> = SLOPE(torque, α) per block of three rows. Five blocks of three, example
  m<sub>H</sub> 0.19, 0.29, 0.59 kg. δa row: 0.01 for α, 0.001 for the variable column. One chart, "Torque vs
  Rotational Acceleration, Determining Rotational Inertia", five series, no trendlines.
  **From the TA boards and the TA group, 2026-11-04.** I<sub>TOT</sub> = I<sub>0</sub> + 2M<sub>T</sub>
  R<sub>T</sub>², M<sub>T</sub> = ONE piece, one under each end of the crossbar. Jeff's board has odd groups
  varying M<sub>T</sub> and even groups varying R<sub>T</sub>. **Saxon's sections use the reverse (his decision,
  2026-11-04), and the page follows him:** odd groups vary R<sub>T</sub> (5, 10, 15, 20, 25, 35 cm) at
  M<sub>T</sub> = 100 or 200 g, graph against R<sub>T</sub>², M<sub>T</sub> = A/2. Even groups vary
  M<sub>T</sub> (50 to 300 g) at fixed R<sub>T</sub>, R<sub>T</sub> = √(A/2). Fits written y = Ax + B. Jeff's
  board puts the whole derivation (τ<sub>T</sub> = r<sub>h</sub>F<sub>T</sub>, I<sub>TOT</sub>α = τ<sub>T</sub> +
  τ<sub>f</sub>, I<sub>TOT</sub> = I<sub>0</sub> + 2M<sub>T</sub>R<sub>T</sub>²) on theory board 1 and only the
  diagram (side view and top-down view) on board 2. No hanging-mass free-body diagram and no a = r<sub>h</sub>α,
  since the sensor measures F<sub>T</sub>. The page keeps those in Going deeper, behind the check table. Last week's I<sub>0</sub> on the board: 0.010 ± 0.002 kg·m². Apparatus: vertical rod clamped to
  the table, crossbar on top, hub at the bottom (r<sub>h</sub> = 0.0210 ± 0.0001 m), string horizontal over a
  guide pulley at the table edge. The tension sensor hangs upside down with the slotted masses, so it reads the
  full tension and belongs in m<sub>H</sub>. A second force sensor taped flat on the T-bar gives ω and was not
  on the T-bar in Lab 8, so this week's intercept should sit above last week's I<sub>0</sub>.
  **Suggestions on the page, not from the files.** One question per group (odd: I<sub>TOT</sub> vs
  R<sub>T</sub>, even: I<sub>TOT</sub> vs M<sub>T</sub>), with τ vs α as the procedure step that gives each
  I<sub>TOT</sub>. Part 1 = one setting from three hanging masses, Part 2 = five settings. The check table
  (m<sub>H</sub>g r<sub>h</sub> bound and bare-bar α 3.9, 5.9, 11.8 rad/s² from I<sub>0</sub> = 0.010), the
  invented example numbers, and the percent difference (exp − act)/act carried over from Lab 8. Whether CON (d)
  uses the group's own Lab 8 I<sub>0</sub> or the class value is left to the TA. Page:
  `lab-guides/09-rotational-dynamics.qmd`.

- **Lab 10, spring and pendulum oscillations** (2026 files, `26 P1 Lab 10 Analysis Template.xlsx` and
  `26 P1 Lab 10 Report Template.docx`, added 2026-11-17). Regular lab, but everyone turns in
  CON: "Submit only the section that you do today (UDA or QPD) for the Part you did (A or B) AND the CONclusion
  that describes the results of BOTH Parts A and B." **From the files.** Part A spring-mass, Part B pendulum.
  Report: per part, a QPD slot (board with question and procedure, annotated setup photo, annotated screenshot
  of "the 30-second image" of the position-time graph with Dt and Dy, Dx for B), and a UDA slot (data table
  with uncertainty analysis, sample calculation board, the two graphs with best-fit functions in y(x) form).
  CON: one paragraph, about 5 to 10 sentences: (a) relationships between the FOUR graphed pairs, (b) the FOUR
  equations in physical symbols with units on all constants, (c) "from the appropriate mean value" the
  experimental k (spring) and length (pendulum), (d) compare with "the force-position graph slope (for k) and
  mean pendulum period (for L)" by percent difference. Sheet: one tab, NO formulas (only Part B's column-A
  labels copy Part A's). Legend J1:J2, yellow (accent4 tint) = raw data, light blue = calculated. Part A
  rows 4 to 23: Dt (s), n, Dy (cm) yellow; A (m), T (s) blue; tMID (s) yellow; Eel (J) blue. Twenty rows for
  0-30s to 570-600s, but the labels for 180-210s, 240-270s and every other window after are blank. Rows 24
  to 26 unlabelled: all blue, then yellow for B/C/D/G and blue for E/F/H, then all blue (read as mean, δa,
  δr). Above Part A: M (kg, E2) and "k =" (G2, N/m) yellow, headed "From F vs x slope". Part B rows 31 to
  50 and 51 to 53, same columns with Dx (cm). M = 0.148 kg prefilled (E28), L (m, E29) yellow, "k = Mg/L"
  in G29 (blue). Graph slots: A1 T vs A, A2 Eel vs t, B1 T vs A, B2 Eel vs t, "Insert Here" merged boxes
  I4:N26, O4:T26, I31:N53, O31:T53. No δa values given anywhere.
  **From the TA meeting, 2026-11-16 (photos in Downloads, PXL_20261116_*).** 50 samples/s for 600 s. Spring
  mass about 35 cm above the cage (motion sensor on the floor in a wire cage, force sensor clamped high on a
  rod with the spring on its hook). Spring oscillations stay below the clamp/bottom of the bar. Click-drag
  across 5 cycles (spring) or 3 cycles (pendulum), "peak to 6th/4th peak", View Stats, record Δx as Δt and Δy
  as Δy or Δx. A second hand wrote "3 peaks for pendulum, 5 peaks for spring". Odd number of students: a
  group of five, the extra student does the UDA whiteboard. Pendulum: brass bob on a V of string from two
  ceiling points, motion sensor on a floor stand at bob height.
  **From the boards in a Lab 10 session, 2026-11-17 evening (PXL_20261118_0050*; Saxon: trust these a little
  more than the meeting notes).** "4 Sample Calculations": (1) T = Δt/n, (2) A = ΔS/2, (3) E<sub>el</sub> =
  ½kA² with k = mg/L for the pendulum and, for Part A, k from F vs Pos with "Apply curve → slope = k", (4) "For
  Conclusion: Calculate k from mean period (part A) OR Calculate L from mean period (part B)" with
  T = 2π√(m/k) → k = 4π²m/T² and T<sub>pend</sub> = 2π√(L/g) → L. View Statistics: Δx → Δt, Δy → ΔS (Δy spring,
  Δx pendulum). mean x̄, abs unc δa, rel unc δr, δr = δa/x̄ or δa = δr·x̄. A drawing of the 0 to 30 s window
  with the n = 5 bracket centred on 15 s. Duration 600 s, collection rate 50/s, m<sub>pend</sub> 0.148 kg,
  ΣF = −kΔx<sub>eq</sub>, an F<sub>sp</sub> vs s sketch with negative slope through 35. Also "T<sub>lin</sub> =
  1.678 s" and an empty "T<sub>tor</sub> =" (meaning unknown, left off the page). Sample CON board ("CON Lab10"
  header): in paragraph form, relationship between T and A for both systems, between E<sub>el</sub> and
  t<sub>mid</sub> for both, both explicit trendline equations for part A and for part B ("Variables & Units!"),
  experimental k and % difference, experimental L and % difference, and a crossed-out last item: the time
  constant (energy down by 1/e, ~63 %) for both setups and which loses energy faster. So the page now says
  exponential fit, four sample calculations in that order, selection centred on t<sub>MID</sub>.
  **Inferences on the page, not from the files.** A = Δy/200 (Δy = highest to lowest, twice the amplitude,
  in cm); tMID = the window midpoint, 15, 45, ... 585 s; Eel = ½ k A² with k from G2 or G29; the reading of
  CON (c) and (d) as k(mean T) against k(F vs x slope) and L(mean T) against the tape-measured L; the primer's
  percent difference 200 %(a − b)/(a + b); suggested δa: Δt 0.02 s (sample spacing), n 0, Δy last digit
  (0.1 cm), tMID 0; the force-position slope taken in Graphical Analysis by switching the horizontal axis; L
  measured from the level of the ceiling points to the bob's centre. Invented example numbers throughout.
  Page: `lab-guides/10-oscillations.qmd`.

### Lab 11: Speed of Sound (added 2026-12-02)

- **Files** (in `files/`, git-ignored): `26 P1 Lab 11 Speed Of Sound Analysis.xlsx`, `26 P1 Lab 11 Report
  Template.docx`. The sheet has headings only: B1 "Collection Rate:" (value in C1) D1 "samples/s", B2 "L0 ="
  (value in C2) D2 "m", row 3 ΔL (cm) / Samples / Δt (s) / d (m) in B to E, data rows 4 to 24 (21 rows, B4 = 5
  prefilled and shaded), A25 mean, A26 δa, A27 δr. No formulas. The report template: an intro paragraph on
  sound as pressure variation, QPD = whiteboard photo + "Screenshot of Software with 1 trial highlighted" +
  "Annotated Photo of Equipment", UDA = "Screenshot of Data table AND graph all in one", CON = whiteboard
  photo. No CON question list.
- **Example report** from an earlier section (Saxon's download, 2026-12-01; real names, so it lives in
  `files/Lab_Whiteboard_Examples/`, git-ignored): rate 10000 samples/s, L0 = 1.312 m (the blue tube),
  ΔL = 5, 25, ..., 125 cm three times each, Δt = (Samples − 1)/rate, d = 2(ΔL/100 + L0), graph d against Δt,
  trendline d = 336.33Δt + 0.194 m, percent error against 340 m/s. Refit 2026-12-02: slope 336 ± 5 m/s,
  intercept 0.19 ± 0.06 m. Its UDA board wrote Δt = (78 − 1)/1.312 m (rate and L0 swapped, numbers right in
  the sheet) and d = 2ΔL/(100 + L0) as one fraction. These two became the page's Common slips, unattributed.
  Its d δa used ΔL's δr (0.2%, 0.008 m), which is what the site's uncertainty guide gives (a mix goes with the
  product rule, and a single given number like L0 has no row), so the page follows it. A true sum rule would give
  0.002 m. Raised with Saxon 2026-12-02, not on the page.
- **The tube** (PASCO WA-9495 instruction sheet 012-08340B, read 2026-12-02, plus Saxon's photos
  PXL_20261202_2208*): outer and inner tubes 1.3 m, diameter 0.15 m, removable plug. The manual says the plug
  goes on the end of the inner tube nearest the speaker, so its top ("Closed", with plug) row reads from the
  open mouth of the outer tube to the inner end of the inner tube, and its bottom ("Open") row reads the whole
  tube, mouth to the far end of the inner tube. Photos: Closed 4/5 ↔ Open 133/134 collapsed, Closed 126 ↔ Open
  255 extended, so the rows differ by 129 cm (first read as the inner tube's length, corrected below). Saxon
  measured the blue tube at about 131.4 cm.
  **Measured on the tube** (Saxon, 2026-12-02, in this order, each superseding the last): the plug is inset
  (first guessed 4 cm, then measured 2.2 to 2.3 cm from the plug's face to the outer edge of its lip, so the lip
  and disc thicknesses cancel and the face the sound hits is about 2.3 cm inside the rim). The top row reads a
  constant 1.5 cm past the white tube's inner end (5 → 3.5 cm, 10 → 8.5 cm from the blue mouth), read as PASCO's
  closed-tube length to the face of their plug seated in the inner end (inference). The bottom row reads true
  from the blue mouth to the far end of the tape (133 on a tape measure at the 133 setting), and the tape ends
  0.6 cm short of the white tube's rim. So L0 = (bottom − top) + 0.6 − 2.3 = 129 + 0.6 − 2.3 = 127.3 cm, and the
  page uses L0 = 1.27 m. Implied: white tube about 131.1 cm, about 3.0 cm of it showing when collapsed (the
  vet's photo estimate was 3.1), blue tube + top row over-counts the air by about 4.4 cm each way, +0.09 m on
  the intercept. Check against the example: at 343 to 345 m/s, L0 = 1.27 predicts 78 samples at 5 cm and 147 or
  148 at 125 cm, against measured means of 78.0 and 147.3. Refit with L0 = 1.27: intercept 0.11 ± 0.06 m,
  through-origin slope 345.8 m/s.
- **Inferences on the page, not from the files.** (The plug at the far end and the 10000 samples/s rate were
  inferences until Saxon confirmed both on 2026-12-02.) The sensor is at the blue tube's mouth and the snap is made beside it.
  The software is Graphical Analysis and n comes from View Statistics. The accepted speed was
  331.4 + 0.6T m/s at the room's temperature until Saxon chose a fixed 343 m/s (2026-12-02). The four CON sentences (no list in the
  template). The δa suggestions: ΔL 0.1 cm, n 1 sample, Δt takes n's δr, d takes ΔL's δr (the guide's mix rule).
  Invented example numbers (n = 100 at ΔL = 45 cm, d = 3.40 m, trendline 341.2 m/s and 0.032 m). The page
  calls an intercept within about 0.1 m of zero normal, from the refit above.
- **The end correction**, Saxon's question: about 0.61 r (0.3 diameters, about 4.5 cm for this tube) beyond an
  open end, for standing waves. It does not enter snap-to-first-echo timing with the sensor at the mouth (the
  only turnaround is the plug), only echo-to-echo timing, and any constant length lands in the intercept.
  Page: `lab-guides/11-speed-of-sound.qmd`, figure `lab-guides/figures/11-tube-lengths.svg` (hand-written SVG).

## Open questions for Saxon

- The rest of the semester's labs, and for each: the question, the measured variables with
  units, the calculated columns, the graph and its linearization, the CON questions and the
  comparison value. (Lab 9 is answered above.)
- Whether the 2026 Lab 6 differs from the 2025 files.
- Exemplar board photos with names cropped out, for the format page.
- Lab 7: what the professor means by "TWO different answers" for the Part 2 kinetic-energy sentence of
  CON paragraph 2 (the page reads it as bouncy conserving kinetic energy whichever cart carries the bar,
  against sticky losing and explodey gaining it); whether the explodey runs start from rest (the page
  assumes so); and whether "everyone submits CON" is Lab 7 only or the new normal.
- Lab 8: what the apparatus is (bar, disc or platform, and what measures F<sub>T</sub>: force sensor, spring
  scale or hanging masses), what drives Part 2 and how the times are taken, whether the 2026 files differ from
  the 2025 ones, which percent difference to use for the two values of α (the page suggests the primer's
  200 %(α₁ − α₂)/(α₁ + α₂)), and whether δa = 0 for θ and Δθ (the page treats them as counted, exact) is what
  the professor expects.
- Lab 9: whether CON (d) compares with the group's own Lab 8 I<sub>0</sub> or the class value (the page
  leaves it to the TA), and which percent difference the professor wants for (c) and (d) (the page uses
  (exp − act)/act, as Lab 8 did).
- Lab 10 (the room boards of 2026-11-17 settled A = ΔS/2, tMID, the three rows and the exponential fit): what
  CON (d) compares L with (the page uses the tape-measured L); which percent difference; the δa values;
  whether the blank column-A labels mean every window or every other one after 180 s (the page says every
  window); which part's UDA board the fifth student in a group of five takes.
- Lab 11 (Saxon confirmed 2026-12-02: the plug is in the far end of the white tube, and the rate is 10000
  samples/s; his group's calculation gave 340 m/s, which is the 15 °C value): which L0 the class uses
  (the page says 1.27 m and allows the blue tube's length); (decided: the accepted speed is a fixed
  343 m/s, Saxon 2026-12-02); whether the software is Graphical Analysis with n from View
  Statistics; the δa values; whether the UDA board goes in the report beside the one screenshot.

## Page plan (proposed 2026-10-11, first version built the same day)

Two layers, because students ask two different questions.

1. **One evergreen page, "What goes on each whiteboard"** (`teaching/labs/02-...qmd`),
   answering "does this look okay?". For each job: a drawing of the board at 3:2 with the
   zones marked (header, question, procedure, and so on), a checklist a student can run
   down before photographing the board, and the rules above. For CON, the paragraph as a
   fill-in template with the units slots visible. A units audit as the last item of every
   checklist.
2. **One short page per lab**, answering "what goes in this part for this lab?", all built
   from one template file so writing a new one is mostly filling in front matter: the
   question with *x* and *y* named, a table of measured variables with units, a table of
   calculated columns with formula and units (that is the UDA sample-calculation list), the
   graph and its linearization and how many trendlines, the CON questions one by one with
   the expected form of each sentence and the comparison value, then a short FAQ and a
   "going deeper" section. Quarto's `{{< meta key >}}` shortcode can pull the front-matter
   values into the template sentences, so the CON template reads with this lab's variables
   in place. These pages double as Saxon's own prep notes.
3. Collect two or three real exemplar boards per job over the semester; a photo of a good
   board answers "does this look okay?" better than any description.
