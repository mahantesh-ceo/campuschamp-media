"""Generates the school-facing Composite Skill Lab proposal & quotation (HTML -> PDF)."""
import html, sys

COMPANY = "CampusChamp"
QUOTE_NO = "CC/CSL/2026-27/001"
QUOTE_DATE = "18 December 2026"
VALID_TILL = "17 January 2027"
YEAR1 = "₹4,50,000"
YEAR2 = "₹2,00,000"
STUDENTS = 40  # per class, textbooks covered

e = html.escape

# ---------------------------------------------------------------- item lists
# (item, specification, qty, unit)
SECTIONS = [
 ("A", "Agriculture & Gardening", "Tools & Equipment", "agri", [
  ("Air thermometer & hygrometer", "Portable, digital LCD display", 1, "no."),
  ("Budding & grafting knife", "Two stainless-steel blades + brass budder, nylon grip", 2, "nos."),
  ("Drip irrigation kit", "16 mm main pipe 15 m, 4 mm feeder 10 m, 20 drippers (4 LPH), connectors, tap adaptor, hole punch, manual", 1, "set"),
  ("Hydroponics tray", "HDPE, 2 × 1 ft, 4-inch deep, with drainage", 1, "no."),
  ("Soil testing kit", "N-P-K & pH test (tablet kit / 3-way soil meter)", 1, "kit"),
  ("Water quality testing kit", "pH, salinity, hardness & nutrient tests with record sheets", 1, "kit"),
  ("Spray pump", "2-litre pressure sprayer", 2, "nos."),
  ("Watering can", "5-litre, plastic", 2, "nos."),
  ("Secateur (pruning shears)", "15 mm stainless-steel blade with lock", 2, "nos."),
  ("Shovel / spade", "Medium blade, 3 ft handle", 2, "nos."),
  ("Hand hoe", "Wooden handle", 2, "nos."),
  ("Hand rake", "12 teeth, 4 ft wooden handle", 2, "nos."),
  ("Hand trowel", "11.5 inch, plastic grip", 4, "nos."),
  ("Weeding hook (khurpi)", "5-inch curved blade", 2, "nos."),
  ("Sickle", "18-inch blade, wooden handle", 4, "nos."),
  ("Gardening scissors", "Stainless steel, 200 mm", 1, "no."),
  ("Gardening gloves", "Washable, reusable", 20, "pairs"),
  ("Weighing scale", "Multipurpose, 2 kg × 10 g", 1, "no."),
  ("Measuring tape", "50 metre", 1, "no."),
  ("Measuring beaker", "250 ml, plastic", 1, "no."),
  ("Plastic bucket", "15 litre", 1, "no."),
  ("Plant pots (gamla)", "4–6 inch", 5, "nos."),
  ("Large planters", "14-inch diameter", 2, "nos."),
  ("Grow bags", "15 × 15 inch, UV-stabilised HDPE, for the school kitchen garden", 20, "nos."),
 ]),
 ("A", "Agriculture & Gardening", "Starter Consumables (Year 1)", "agri", [
  ("Seeds", "Vegetables, greens & maize, selected for local season", 1, "set"),
  ("Plant saplings", "Mango, jamun, rose, hibiscus, duranta, money plant", 6, "nos."),
  ("Cocopeat blocks", "1 kg each", 2, "nos."),
  ("Vermicompost / organic manure", "10 kg", 1, "bag"),
  ("Nursery bags", "5 × 7 inch, 50 micron", 40, "nos."),
  ("Rooting hormone powder", "100 g", 1, "bottle"),
  ("Sphagnum moss", "250 g, for air layering", 1, "pack"),
  ("Grafting tape", "1-inch elastic bundle", 1, "roll"),
  ("Potting mix, sand & gunny bags", "For nursery & composting practicals", 1, "set"),
  ("PVC pipe", "3-inch × 5 ft (vertical / tower garden)", 1, "no."),
  ("Labelling markers & masks", "Markers (3–4 colours), box of disposable masks", 1, "set"),
 ]),
 ("B", "Electronics & Robotics", "Electronics Tools & Modules (4 group sets)", "elec", [
  ("Arduino UNO–compatible board", "ATmega328P, with USB cable & case", 4, "nos."),
  ("ESP32 development board", "Wi-Fi + Bluetooth, for IoT & AI projects", 4, "nos."),
  ("Breadboard", "400-point, solderless", 4, "nos."),
  ("LCD display", "16 × 2 with I2C interface", 4, "nos."),
  ("7-segment display", "4-digit LED module", 4, "nos."),
  ("I2C expander module", "PCF8574", 4, "nos."),
  ("Relay module", "5 V, 10 A, 2-channel", 4, "nos."),
  ("Motor driver", "L298 dual H-bridge", 4, "nos."),
  ("DC gear motor", "12 V, 150 RPM", 4, "nos."),
  ("Servo motor", "Metal gear", 4, "nos."),
  ("Submersible water pump", "DC 12 V, 3 W (smart irrigation)", 4, "nos."),
  ("DC power adapter", "12 V, 2 A", 4, "nos."),
  ("Temperature & humidity sensor", "DHT11", 4, "nos."),
  ("Humidity sensor module", "20–95 % RH", 4, "nos."),
  ("Soil moisture sensor", "FC-28 with LM393 comparator", 4, "nos."),
  ("Ultrasonic distance sensor", "HC-SR04, 1 cm – 4 m", 4, "nos."),
  ("IR obstacle sensor", "2–30 cm adjustable", 4, "nos."),
  ("PIR motion sensor", "Passive infrared", 4, "nos."),
  ("Gas sensor", "MQ-5 (LPG / natural gas)", 4, "nos."),
  ("Digital multimeter", "Voltage, current, resistance; DC 200 mV – 1 kV", 4, "nos."),
  ("Digital voltage tester pen", "Non-contact", 4, "nos."),
  ("Soldering kit", "15–30 W iron, stand, desoldering pump, flux, wick, tips, solder wire", 4, "sets"),
  ("Soldering helping hand", "Crocodile clips, LED light, magnifier", 4, "nos."),
  ("Hot glue gun", "With glue sticks", 4, "nos."),
  ("Long-nose pliers", "4.5 inch", 4, "nos."),
  ("Wire stripper & cutter", "Spring-loaded", 4, "nos."),
  ("Screwdriver set", "40-piece multi-bit", 4, "sets"),
  ("Precision screwdriver set", "6-piece", 1, "set"),
  ("Hand saw", "6 inch", 4, "nos."),
  ("Hand tool kit with mini drill", "Hammer, hex keys, spanners, ratchet, knife, mini drill", 2, "sets"),
 ]),
 ("B", "Electronics & Robotics", "Robotics Kits", "elec", [
  ("Smart robot car kit", "2WD chassis, 2 geared motors, wheels, castor, battery holder, switch", 4, "kits"),
  ("Line-follower sensor array", "5-channel IR", 4, "nos."),
  ("Bluetooth module", "HC-05, for mobile-controlled robots", 4, "nos."),
  ("Robotic arm kit", "4-DOF, with servo motors & mounting hardware", 2, "kits"),
  ("ESP32-CAM module", "Camera board for AI / image-recognition projects", 2, "nos."),
  ("Rechargeable Li-ion cells", "18650, with 2 smart chargers", 8, "nos."),
  ("Robotics project guide cards", "Step-by-step build cards (line follower, obstacle avoider, Bluetooth car, robotic arm)", 1, "set"),
 ]),
 ("B", "Electronics & Robotics", "Electronic Components & Consumables", "elec", [
  ("Jumper wires", "Male–male, male–female, female–female", 240, "nos."),
  ("LEDs", "5 mm, assorted colours", 80, "nos."),
  ("Resistor kit", "600 pcs, 20 values (0 Ω – 1 MΩ), labelled", 2, "kits"),
  ("Capacitors", "Ceramic 0.1 µF & electrolytic 10 µF", 16, "nos."),
  ("Diodes", "1N4007", 16, "nos."),
  ("Transistors", "BC547 / BC548", 16, "nos."),
  ("Potentiometers", "10 kΩ with switch", 5, "nos."),
  ("Active buzzers", "5 V", 8, "nos."),
  ("Toggle switches", "SPST", 6, "nos."),
  ("General-purpose PCB", "FR2, 140 × 90 mm", 16, "nos."),
  ("Berg strips", "Male & female, 40-pin", 16, "nos."),
  ("Hook-up wire", "Red & black, 100 m each", 2, "sets"),
  ("9 V rechargeable batteries", "With 2 chargers and battery clips", 5, "nos."),
  ("Coin cells", "3 V", 40, "nos."),
  ("Copper conductive tape", "Medium thickness", 1, "box"),
  ("Pulleys", "1-inch with hook", 4, "nos."),
  ("Prototyping craft set", "Cardboard, chart paper, A4 ream, cotton thread, sandpaper, paper cutters", 1, "set"),
  ("Safety masks", "Disposable", 100, "nos."),
 ]),
 ("C", "Banking & Finance", "Banking & Finance Learning Kit", "fin", [
  ("Mock bank kit", "Printed cheque books, deposit & withdrawal slips, passbooks, KYC & account-opening forms, loan application forms", 1, "set"),
  ("Calculators", "12-digit", 20, "nos."),
  ("Play currency set", "Notes & coins, for budgeting and bank-counter role play", 4, "sets"),
  ("Financial literacy board games", "Saving, investing & entrepreneurship themes", 2, "nos."),
  ("Mock bank counter display", "Printed counter signage: Cash, Deposits, Loans, Enquiry", 1, "set"),
  ("Digital banking simulations", "UPI, net-banking & fraud-awareness simulations (on LMS)", 1, "licence"),
 ]),
 ("D", "Lab Safety", "Safety Corner (as per CBSE Section 4)", "safe", [
  ("Fire extinguisher", "ABC type, 2 kg, with wall mount", 1, "no."),
  ("First-aid box", "Fully stocked", 1, "no."),
  ("Safety gloves", "For electrical & gardening work", 15, "pairs"),
  ("Lab aprons", "Small & medium sizes", 15, "nos."),
  ("Rubber floor mats", "Insulating, beside workbenches", 8, "nos."),
  ("Fire sand buckets with stand", "10 litre", 2, "nos."),
  ("Lockable storage box", "For fertilisers & chemicals", 1, "no."),
  ("Safety posters", "A3, laminated: electrical, gardening, tool & handwash safety", 1, "set"),
 ]),
 ("E", "Lab Identity", "Branding & Learning Displays", "safe", [
  ("Lab name board", "“Composite Skill Lab” with school name", 1, "no."),
  ("Three-forms-of-work wall charts", "Life Forms · Machines & Materials · Human Services", 1, "set"),
  ("Project & process charts", "Kitchen garden, circuits, robotics, banking process charts", 1, "set"),
  ("Toolkit labels & inventory register", "Labelled storage system with issue/return register", 1, "set"),
 ]),
 ("F", "Learning Resources", "Textbooks, LMS & Teacher Resources", "res", [
  ("Skill textbook – Class 6", "Full-colour, 3 units + projects + portfolio pages", STUDENTS, "copies"),
  ("Skill textbook – Class 7", "Full-colour, 3 units + projects + portfolio pages", STUDENTS, "copies"),
  ("Skill textbook – Class 8", "Full-colour, 3 units + projects + portfolio pages", STUDENTS, "copies"),
  ("Skill textbook – Class 9", "Full-colour, two vocations per theme", STUDENTS, "copies"),
  ("Skill textbook – Class 10", "Full-colour, two vocations per theme + capstone", STUDENTS, "copies"),
  ("Teacher's edition", "One per class, with answers & assessment rubrics", 5, "copies"),
  ("Teacher handbook", "110-hour lesson plans, safety SOPs, Kaushal Mela guide", 1, "set"),
  ("LMS – school licence", "Students of Classes 6–10 + teachers, 1 academic year", 1, "licence"),
 ]),
 ("G", "Services", "Installation, Training & Support (Year 1)", "res", [
  ("Delivery & installation", "Delivery, unpacking, lab arrangement, labelling & inventory hand-over", 1, "job"),
  ("Teacher training – onboarding", "2-day on-site programme for skill teachers", 1, "programme"),
  ("Refresher training", "One online session per term", 3, "sessions"),
  ("On-site support visits", "One visit per term: lab audit, maintenance, teacher support", 3, "visits"),
  ("Helpdesk support", "Phone / WhatsApp / email, school days", 1, "year"),
  ("Kaushal Mela support", "Planning kit & on-day support for the annual skills fair", 1, "event"),
 ]),
]

lab_lines = sum(len(s[4]) for s in SECTIONS if s[3] in ("agri", "elec", "fin", "safe"))
lab_pieces = sum(it[2] for s in SECTIONS if s[3] in ("agri", "elec", "fin", "safe") for it in s[4])
all_lines = sum(len(s[4]) for s in SECTIONS)
book_copies = STUDENTS * 5

CURRICULUM = [
 ("Class 6", "Kitchen garden from seed", "Circuits: LED, switch & battery; first torch", "Money, needs vs wants, pocket-money budget"),
 ("Class 7", "Plant nursery, compost & vermicompost", "Buzzer alarm; first soldering project", "Banks, passbook & simple interest"),
 ("Class 8", "Hydroponics & drip irrigation", "Arduino: automatic night lamp, home automation", "UPI, digital payments & fraud safety"),
 ("Class 9", "Soil & water testing; organic farming", "IoT: soil-moisture auto-watering; robot car", "Savings, investments & insurance"),
 ("Class 10", "Smart farming & selling produce", "Smart-farm monitor; robotic arm & AI camera", "Loans, credit & business plan (capstone)"),
]

COMPLIANCE = [
 ("Labs must cover all three forms of work", "Agriculture & Gardening (Life Forms), Electronics & Robotics (Machines & Materials), Banking & Finance (Human Services)"),
 ("At least three skill subjects in the lab", "Three complete subjects with tools, curriculum, textbooks and LMS content"),
 ("110 hours of skill education per year, Classes 6–10", "Textbooks and teacher handbook planned for 110 hours per class per year"),
 ("Middle stage: one project per form of work every year", "Three projects per class (Classes 6–8): nine projects by the end of Class 8"),
 ("Classes 9–10: exposure to six vocations (two per form of work)", "Each theme is split into two vocations in the Class 9 and 10 books"),
 ("Tools as per CBSE Annexure 1 (for a class of 40)", "Agriculture and Electronics kits follow the Annexure 1 lists; robotics kits added"),
 ("Safety corner, safety tools, posters and drills (Section 4)", "Complete safety corner supplied; safety SOPs and drill plan in the teacher handbook"),
 ("Integrating Artificial Intelligence (Section 5)", "IoT and AI projects with ESP32 and ESP32-CAM; AI activities on the LMS"),
 ("Assessment through observation, portfolios and projects", "Portfolio pages in every textbook; rubric-based project assessment on the LMS"),
 ("Annual Kaushal Mela (skills fair)", "Kaushal Mela planning kit and on-day support"),
 ("Trained teachers for skill education", "2-day onboarding, termly refresher sessions and helpdesk"),
]

# ---------------------------------------------------------------- HTML helpers
def item_table(sec):
    letter, theme, title, key, items = sec
    rows = "".join(
        f"<tr><td class='num'>{i}</td><td class='it'>{e(it)}</td><td class='sp'>{e(sp)}</td><td class='q'>{q}&nbsp;{e(u)}</td></tr>"
        for i, (it, sp, q, u) in enumerate(items, 1))
    return f"""
    <div class="annex-block">
      <div class="annex-head {key}"><span class="tag">{letter}</span><div><div class="t1">{e(theme)}</div><div class="t2">{e(title)}</div></div><div class="cnt">{len(items)} items</div></div>
      <table class="items"><thead><tr><th class='num'>#</th><th>Item</th><th>Specification</th><th class='q'>Quantity</th></tr></thead><tbody>{rows}</tbody></table>
    </div>"""

def page_header(title, kicker):
    return f"""<div class="ph"><div class="brand"><span class="dot"></span>{COMPANY}</div><div class="phr">Composite Skill Lab Proposal · {QUOTE_NO}</div></div>
    <div class="kicker">{e(kicker)}</div><h2>{e(title)}</h2>"""

css = open(sys.argv[1]).read() if len(sys.argv) > 1 else ""

curr_rows = "".join(f"<tr><td class='cls'>{c}</td><td>{e(a)}</td><td>{e(b)}</td><td>{e(f)}</td></tr>" for c, a, b, f in CURRICULUM)
comp_rows = "".join(f"<tr><td class='req'>{e(r)}</td><td class='ok'>✓</td><td>{e(h)}</td></tr>" for r, h in COMPLIANCE)
annex = "".join(item_table(s) for s in SECTIONS)

def count(key):
    return sum(len(s[4]) for s in SECTIONS if s[3] == key), sum(it[2] for s in SECTIONS if s[3] == key for it in s[4])

agri_n, agri_p = count("agri"); elec_n, elec_p = count("elec"); fin_n, fin_p = count("fin"); safe_n, safe_p = count("safe")

doc = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Composite Skill Lab Proposal – {COMPANY}</title><style>{css}</style></head><body>

<!-- ============================ P1 CHALLENGE ============================ -->
<section class="page p1">
  <div class="hero">
    <div class="hero-top"><div class="brand light"><span class="dot"></span>{COMPANY}</div>
      <div class="meta">Quotation No. <b>{QUOTE_NO}</b><br>Date: {QUOTE_DATE} · Valid till {VALID_TILL}</div></div>
    <div class="hero-kicker">Proposal · Prepared for the Principal and Management</div>
    <h1>Composite Skill Lab<br><span>A complete, CBSE-aligned skill programme for Classes 6 to 10</span></h1>
  </div>

  <div class="edu">
    <div class="edu-title">What is a Composite Skill Lab, and why now?</div>
    <div class="edu-grid">
      <div class="edu-item"><div class="ei-h">Mandated by CBSE</div><p>CBSE Circular No. Skill-75/2024 (23 Aug 2024) directs every affiliated school to set up a Composite Skill Lab. It is required for schools seeking fresh affiliation.</p></div>
      <div class="edu-item"><div class="ei-h">A full subject, 110 hrs a year</div><p>NEP 2020 and NCF-SE 2023 make Vocational Education a mandatory subject for Classes 6–10, with 110 hours in every year's timetable.</p></div>
      <div class="edu-item"><div class="ei-h">Three forms of work</div><p>Every student learns by doing across <b>Life Forms</b>, <b>Machines &amp; Materials</b> and <b>Human Services</b>, assessed through projects and portfolios.</p></div>
      <div class="edu-item"><div class="ei-h">One room, every class</div><p>A single multi-sector lab (min. 400 sq ft for Classes 6–10) where students build, grow and present, ending each year with a <b>Kaushal Mela</b> (skills fair).</p></div>
    </div>
  </div>

  
  <div class="sec-label dark">The challenge for every CBSE school</div>
  <div class="probs">
    <div class="pb"><div class="pb-n">01</div><div><div class="pb-h">It is mandatory, and it will be inspected</div><p>The lab must exist and work: CBSE requires it of every affiliated school and checks it for fresh affiliation.</p></div></div>
    <div class="pb"><div class="pb-n">02</div><div><div class="pb-h">No ready curriculum for the school's themes</div><p>Three projects a year per class, 110 hours, two vocations per theme in Classes 9–10, all to be planned.</p></div></div>
    <div class="pb"><div class="pb-n">03</div><div><div class="pb-h">Few trained skill teachers</div><p>NCF-SE itself notes most schools will not have a trained vocational teacher.</p></div></div>
    <div class="pb"><div class="pb-n">04</div><div><div class="pb-h">100+ items, many vendors</div><p>Specifications, quantities for 40 students, quality checks and deliveries from several suppliers.</p></div></div>
    <div class="pb"><div class="pb-n">05</div><div><div class="pb-h">Safety and liability</div><p>Sharp tools, electricity, soldering and fertilisers in a room used by 11-year-olds.</p></div></div>
    <div class="pb"><div class="pb-n">06</div><div><div class="pb-h">The lab goes idle after Year 1</div><p>Consumables run out, kits break, teachers change, and the lab turns into a store room.</p></div></div>
  </div>

  <div class="answer">
    <div class="an-k">Our answer</div>
    <div class="an-h">A ready, running Composite Skill Lab, not just a box of equipment.</div>
    <p>{COMPANY} designs, equips, teaches and maintains the lab for you: three CBSE-aligned themes, every tool and kit, a textbook for each class, an LMS, teacher training and year-round support. Live in 4 weeks, and kept running every year after.</p>
  </div>
  <div class="sec-label">Your three skill themes</div>
  <div class="themes">
    <div class="theme agri"><div class="th-k">Life Forms</div><div class="th-n">Agriculture &amp; Gardening</div><div class="th-d">Kitchen garden, nursery, hydroponics, drip irrigation, soil &amp; water testing</div></div>
    <div class="theme elec"><div class="th-k">Machines &amp; Materials</div><div class="th-n">Electronics &amp; Robotics</div><div class="th-d">Circuits, Arduino, IoT, sensors, robot cars, robotic arm, AI camera</div></div>
    <div class="theme fin"><div class="th-k">Human Services</div><div class="th-n">Banking &amp; Finance</div><div class="th-d">Budgeting, banking, digital payments, saving, investing, insurance</div></div>
  </div>
</section>

<!-- ============================ P2 PROBLEM -> SOLUTION ============================ -->
<section class="page">
  {page_header("Every challenge, solved", "The problem and our solution")}
  <p class="lead">Setting up a Composite Skill Lab is not a purchase. It is a new subject for five classes. Here is what schools typically struggle with, what it costs them, and exactly how {COMPANY} removes each problem.</p>
  <table class="ps"><thead><tr><th>The challenge</th><th>What it means for the school</th><th>How {COMPANY} solves it</th></tr></thead><tbody>
    <tr><td class="c">CBSE mandate &amp; inspection</td><td>Risk during affiliation and inspection if the lab is missing, incomplete or unused.</td><td>A lab built on the CBSE guidelines, covering all three forms of work, with a signed inventory and hand-over certificate ready for inspection.</td></tr>
    <tr><td class="c">Choosing the right themes</td><td>Themes must cover Life Forms, Machines &amp; Materials and Human Services and suit the school's context.</td><td>Agriculture &amp; Gardening, Electronics &amp; Robotics, and Banking &amp; Finance: low running cost, high engagement and strong career links.</td></tr>
    <tr><td class="c">Curriculum for 110 hours</td><td>Teachers must design three projects a year for five classes, plus two vocations per theme in Classes 9–10.</td><td>A complete curriculum map and a textbook for every class, with a teacher handbook containing 110-hour lesson plans.</td></tr>
    <tr><td class="c">No trained skill teacher</td><td>Hiring is costly; untrained teachers lose confidence and classes stall.</td><td>2-day on-site onboarding, termly refresher sessions, termly visits and a helpdesk on school days.</td></tr>
    <tr><td class="c">Buying 100+ items</td><td>Weeks of vendor calls, wrong specifications, missing pieces, no single accountable party.</td><td>One supplier for {all_lines} line items, sized for a class of 40, delivered, installed, labelled and handed over.</td></tr>
    <tr><td class="c">Safety</td><td>Injuries, electrical hazards and chemical exposure become the school's liability.</td><td>A full safety corner, insulating mats, gloves and aprons, lockable chemical storage, posters and safety SOPs for every activity.</td></tr>
    <tr><td class="c">New-style assessment</td><td>CBSE expects assessment through observation, portfolios and projects, not written tests.</td><td>Portfolio pages in every textbook and rubric-based project tracking on the LMS.</td></tr>
    <tr><td class="c">AI &amp; technology integration</td><td>CBSE urges AI in the lab, but few schools know where to start.</td><td>IoT and AI projects using ESP32 boards and AI camera modules, plus coding and AI activities on the LMS.</td></tr>
    <tr><td class="c">Annual Kaushal Mela</td><td>A skills fair every year, with projects to show parents and the community.</td><td>Every class completes three showcase projects a year; we provide a Kaushal Mela planning kit and on-day support.</td></tr>
    <tr><td class="c">Keeping the lab alive</td><td>Without upkeep, the lab is unused by Year 2: a wasted investment.</td><td>An annual plan: new textbooks, LMS renewal, training, termly visits and yearly lab upgradation with fresh consumables and new kits.</td></tr>
  </tbody></table>
</section>

<!-- ============================ PAGE 3: THEMES & CURRICULUM ============================ -->
<section class="page">
  {page_header("Three themes, five years of learning", "Our solution · programme design")}
  <div class="themes big">
    <div class="theme agri"><div class="th-k">Life Forms</div><div class="th-n">Agriculture &amp; Gardening</div>
      <p>Students grow, propagate and care for plants using modern, sustainable methods: kitchen gardens, nurseries, composting, hydroponics and drip irrigation, then test soil and water like real agronomists.</p>
      <div class="voc"><b>Class 9–10 vocations:</b> Organic Gardening · Nursery &amp; Smart Farming</div></div>
    <div class="theme elec"><div class="th-k">Machines &amp; Materials</div><div class="th-n">Electronics &amp; Robotics</div>
      <p>From a first LED circuit to programmed robots. Students solder, code Arduino and ESP32 boards, build sensor-based IoT systems and robots, and meet AI through camera-based projects.</p>
      <div class="voc"><b>Class 9–10 vocations:</b> Electronics &amp; IoT · Robotics &amp; Automation</div></div>
    <div class="theme fin"><div class="th-k">Human Services</div><div class="th-n">Banking &amp; Finance</div>
      <p>Students run a mock bank, manage budgets, learn digital payments safely, and understand saving, interest, insurance, loans and investing, ending with a business plan.</p>
      <div class="voc"><b>Class 9–10 vocations:</b> Personal Finance · Banking &amp; Insurance</div></div>
  </div>

  <div class="sec-label dark">Curriculum map: one project per theme, every year</div>
  <table class="curr"><thead><tr><th>Class</th><th class="agri">Agriculture &amp; Gardening</th><th class="elec">Electronics &amp; Robotics</th><th class="fin">Banking &amp; Finance</th></tr></thead><tbody>{curr_rows}</tbody></table>

  <div class="callout"><b>Themes that work together.</b> In Class 9, the Electronics project builds an automatic watering system for the school garden. At the Kaushal Mela, students sell the garden's produce and the Finance students keep the accounts. One lab, three subjects, one connected learning experience.</div>
</section>

<!-- ============================ PAGE 2: CBSE COMPLIANCE ============================ -->
<section class="page">
  {page_header("How this programme meets every CBSE requirement", "Our solution · CBSE compliance")}
  <p class="lead">The proposal is built directly on the CBSE <i>Guidelines for Setting Up Composite Skill Lab</i>, NEP 2020 and NCF-SE 2023. Each requirement below is covered by a specific part of our solution, so the school is ready for inspection and affiliation reviews from day one.</p>
  <table class="comp"><thead><tr><th>CBSE / NCF-SE requirement</th><th></th><th>How {COMPANY} delivers it</th></tr></thead><tbody>{comp_rows}</tbody></table>

  <div class="two">
    <div class="card"><div class="card-h">What the school gains</div><ul>
      <li>Full compliance with the CBSE Composite Skill Lab mandate</li>
      <li>A ready, working skill subject for Classes 6–10 from the first term</li>
      <li>A showcase lab for parents, visitors and admissions</li>
      <li>Student projects and portfolios ready for the annual Kaushal Mela</li>
      <li>Trained teachers with lesson plans, so no extra hiring is needed</li>
    </ul></div>
    <div class="card"><div class="card-h">What students gain</div><ul>
      <li>Hands-on skills in farming, technology and money management</li>
      <li>Early exposure to careers in agri-tech, robotics, AI and banking</li>
      <li>21st-century skills: problem-solving, teamwork, communication</li>
      <li>Projects that link Science, Maths and Social Science</li>
      <li>Financial literacy that lasts a lifetime</li>
    </ul></div>
  </div>
</section>

<!-- ============================ PAGE 5: IMPLEMENTATION & SUPPORT ============================ -->
<section class="page">
  {page_header("From purchase order to a working lab in 4 weeks", "Our solution · implementation")}
  <div class="timeline">
    <div class="tl-step"><div class="tl-w">Week 1</div><div class="tl-t">Kick-off</div><div class="tl-d">Purchase order and advance received; site visit to confirm room, garden area and power points; lab layout finalised with the school.</div></div>
    <div class="tl-step"><div class="tl-w">Week 2–3</div><div class="tl-t">Supply</div><div class="tl-d">All kits, robotics sets, safety items and displays dispatched; textbooks printed; LMS accounts created for students and teachers.</div></div>
    <div class="tl-step"><div class="tl-w">Week 3</div><div class="tl-t">Installation</div><div class="tl-d">Delivery, unpacking, labelling and arrangement; safety corner and wall charts installed; garden grow-bags and drip line set up.</div></div>
    <div class="tl-step"><div class="tl-w">Week 4</div><div class="tl-t">Training &amp; hand-over</div><div class="tl-d">2-day teacher onboarding; demo classes; inventory register and hand-over certificate signed with the school.</div></div>
    <div class="tl-step"><div class="tl-w">Ongoing</div><div class="tl-t">Support</div><div class="tl-d">Termly visits and refreshers, helpdesk, Kaushal Mela support and year-end review.</div></div>
  </div>

  <div class="two">
    <div class="card"><div class="card-h">Our support commitment</div>
      <table class="sla"><tr><td>Helpdesk</td><td>Phone, WhatsApp, email on school days</td></tr>
      <tr><td>Response</td><td>Within 1 working day</td></tr>
      <tr><td>On-site visits</td><td>One per term (3 per year)</td></tr>
      <tr><td>Refresher training</td><td>One online session per term</td></tr>
      <tr><td>Warranty</td><td>6 months on electronic modules and robotics kits against manufacturing defects</td></tr>
      <tr><td>Hand-over</td><td>Signed inventory register &amp; completion certificate</td></tr></table></div>
    <div class="card"><div class="card-h">Lab safety, built in</div><ul>
      <li>Fire extinguisher, sand buckets and first-aid box at the entrance</li>
      <li>Insulating rubber mats at electronics benches</li>
      <li>Gloves and aprons for every working group</li>
      <li>Lockable storage for fertilisers and chemicals</li>
      <li>Laminated safety posters and a termly safety-drill plan</li>
      <li>Safety SOPs for every activity in the teacher handbook</li></ul></div>
  </div>
</section>

<!-- ============================ PAGE 4: TEXTBOOKS, LMS, TRAINING, ROBOTICS ============================ -->
<section class="page">
  {page_header("What you get", "Features")}
  <div class="sec-label">Everything included</div>
  <div class="tiles">
    <div class="tile"><div class="tv">{lab_lines}</div><div class="tl">lab items supplied<br><small>{lab_pieces:,} pieces in total</small></div></div>
    <div class="tile"><div class="tv">5</div><div class="tl">textbooks, one per class<br><small>Classes 6–10 · {book_copies} student copies</small></div></div>
    <div class="tile"><div class="tv">LMS</div><div class="tl">learning platform<br><small>videos, projects, quizzes, portfolios</small></div></div>
    <div class="tile"><div class="tv">2</div><div class="tl">days of teacher training<br><small>+ termly refreshers, visits &amp; helpdesk</small></div></div>
    <div class="tile"><div class="tv">10</div><div class="tl">robotics kits<br><small>4 robot cars · 2 robotic arms · 4 sensor sets</small></div></div>
    <div class="tile"><div class="tv">✓</div><div class="tl">safety corner<br><small>as per CBSE Section 4</small></div></div>
  </div>
  <div class="sec-gap"></div>
  <div class="grid2">
    <div class="card feat"><div class="card-h">Skill textbooks, Classes 6–10</div>
      <ul><li>One full-colour book per class, covering all three themes</li>
      <li>Step-by-step projects with photos, safety notes and checklists</li>
      <li>Portfolio and reflection pages for CBSE-style assessment</li>
      <li>Teacher's edition with answers, rubrics and 110-hour lesson plans</li>
      <li>Year 1: {STUDENTS} copies per class ({book_copies} total) + 5 teacher's editions</li></ul></div>
    <div class="card feat"><div class="card-h">Learning Management System (LMS)</div>
      <ul><li>Video lessons and project walkthroughs for every chapter</li>
      <li>Quizzes, worksheets and digital project portfolios</li>
      <li>Banking and UPI simulations; coding and AI activities</li>
      <li>Teacher dashboard to track progress and assessment</li>
      <li>Works on the school's smart TV, IT lab and student devices</li></ul></div>
    <div class="card feat"><div class="card-h">Teacher training &amp; support</div>
      <ul><li>2-day on-site onboarding for skill teachers at installation</li>
      <li>One online refresher session every term</li>
      <li>One on-site visit every term: lab audit, maintenance, teacher support</li>
      <li>Helpdesk on school days by phone, WhatsApp and email</li>
      <li>Kaushal Mela planning kit and on-day support</li></ul></div>
    <div class="card feat"><div class="card-h">Robotics kits</div>
      <ul><li>4 smart robot car kits with line-follower sensors</li>
      <li>4 Bluetooth modules for mobile-controlled robots</li>
      <li>2 robotic arm kits (4-DOF, servo-driven)</li>
      <li>2 ESP32-CAM boards for AI and image-recognition projects</li>
      <li>Rechargeable Li-ion cells with smart chargers and build cards</li></ul></div>
  </div>
  <div class="callout green"><b>Designed for a class of 40.</b> Every practical runs in four groups of ten, exactly as the CBSE tool lists are sized, so every student works hands-on in every session.</div>
</section>

<!-- ============================ ANNEXURE A ============================ -->
<section class="page annex">
  {page_header("Annexure A: Complete list of items supplied", "Features · detailed scope")}
  <p class="lead">Every item below is included in the Year 1 set-up. Quantities are sized for a class of 40 students working in four groups, in line with Annexure 1 of the CBSE guidelines. Total: <b>{all_lines} line items</b>.</p>
  {annex}
</section>

<!-- ============================ PAGE 6: COMMERCIALS ============================ -->
<section class="page">
  {page_header("Commercial proposal", "Investment")}
  <p class="lead">One simple price for the complete programme described in this proposal: no hidden costs, no separate bills for books, software or training.</p>
  <div class="price-wrap">
    <div class="price y1">
      <div class="pr-k">Year 1 · complete set-up</div><div class="pr-v">{YEAR1}</div><div class="pr-s">inclusive of GST · one-time</div>
      <ul>
        <li>Agriculture &amp; Gardening kit: {agri_n} items, {agri_p} pieces</li>
        <li>Electronics &amp; Robotics kit: {elec_n} items, {elec_p} pieces, incl. robotics kits</li>
        <li>Banking &amp; Finance learning kit: {fin_n} items</li>
        <li>Safety corner and lab branding: {safe_n} items</li>
        <li>5 textbooks, {book_copies} student copies + 5 teacher's editions</li>
        <li>Teacher handbook with 110-hour lesson plans</li>
        <li>LMS licence for students and teachers (1 year)</li>
        <li>Delivery, installation and inventory hand-over</li>
        <li>2-day teacher training + 3 refresher sessions</li>
        <li>3 on-site support visits, helpdesk, Kaushal Mela support</li>
      </ul></div>
    <div class="price y2">
      <div class="pr-k">Year 2 onwards · per year</div><div class="pr-v">{YEAR2}</div><div class="pr-s">inclusive of GST · annual</div>
      <ul>
        <li>New textbooks for Classes 6–10 ({STUDENTS} per class)</li>
        <li>LMS licence renewal with updated content</li>
        <li>Teacher training: refreshers + onboarding of any new teacher</li>
        <li>3 on-site support visits and helpdesk</li>
        <li><b>Lab upgradation:</b> replenishment of seeds, components and consumables, replacement of worn tools, and new project kits every year</li>
        <li>Kaushal Mela support</li>
      </ul></div>
  </div>

  <div class="two">
    <div class="card"><div class="card-h">Payment terms</div>
      <table class="sla"><tr><td>Year 1</td><td>50% with purchase order · 40% on delivery &amp; installation · 10% on completion of teacher training</td></tr>
      <tr><td>Year 2 onwards</td><td>100% at the start of each academic year (April)</td></tr>
      <tr><td>Validity</td><td>This quotation is valid till {VALID_TILL}</td></tr>
      <tr><td>Taxes</td><td>All prices are inclusive of GST</td></tr></table></div>
    <div class="card"><div class="card-h">To be provided by the school</div><ul>
      <li>One room of at least 400 sq ft with lights, fans and power points</li>
      <li>Work tables, stools and storage cupboards</li>
      <li>Smart TV / display (already available)</li>
      <li>Sink and water connection (already available)</li>
      <li>Open ground or terrace space for 20 grow-bags</li>
      <li>Skill teacher(s) to attend training and run classes</li></ul></div>
  </div>
  <div class="fine">Quoted for up to {STUDENTS} students per class (one section each, Classes 6–10). Additional sections or students are supplied at proportional cost. Delivery within 4 weeks of purchase order and advance.</div>
</section>

<!-- ============================ ACCEPTANCE ============================ -->
<section class="page accept">
  {page_header("Acceptance", "Next steps")}
  <ol class="steps">
    <li><b>Confirm</b> by signing below or issuing a purchase order quoting <b>{QUOTE_NO}</b>.</li>
    <li><b>Advance:</b> release 50% of the Year 1 amount to begin supply.</li>
    <li><b>Site visit:</b> our team visits within one week to finalise the room and garden layout.</li>
    <li><b>Go live:</b> the lab is installed and teachers are trained within 4 weeks.</li>
  </ol>
  <div class="sign">
    <div class="sg"><div class="sg-h">For the School</div><div class="line"></div><div class="sg-l">Name &amp; designation</div><div class="line"></div><div class="sg-l">Signature, date &amp; school seal</div></div>
    <div class="sg"><div class="sg-h">For {COMPANY}</div><div class="line"></div><div class="sg-l">Authorised signatory</div><div class="line"></div><div class="sg-l">Signature &amp; date</div></div>
  </div>
  <div class="sec-label">Why {COMPANY}</div>
  <div class="why">
    <div class="w"><div class="w-h">One partner, end to end</div><p>Kits, robotics, textbooks, LMS, installation and training from a single team, with one point of contact.</p></div>
    <div class="w"><div class="w-h">Built on CBSE guidelines</div><p>Tool lists, themes and projects mapped to the CBSE Composite Skill Lab guidelines and NCF-SE 2023.</p></div>
    <div class="w"><div class="w-h">Live in 4 weeks</div><p>From purchase order to a working lab with trained teachers in four weeks.</p></div>
    <div class="w"><div class="w-h">Support all year</div><p>Termly visits, refreshers, helpdesk and an upgraded lab every year.</p></div>
  </div>
  <div class="thanks">Thank you for considering {COMPANY}.<br><span>Together, let's give every student the joy of learning by doing.</span></div>
  <div class="fine">References: CBSE Circular No. Skill-75/2024 dated 23 August 2024; CBSE Guidelines for Setting Up Composite Skill Lab; National Education Policy 2020; National Curriculum Framework for School Education 2023.</div>
</section>
</body></html>"""

open(sys.argv[2], "w").write(doc)
print("lab lines", lab_lines, "pieces", lab_pieces, "all lines", all_lines, "agri", agri_n, agri_p, "elec", elec_n, elec_p, "fin", fin_n, fin_p, "safe", safe_n, safe_p)
