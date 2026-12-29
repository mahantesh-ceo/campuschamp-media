"""B M Patil School, Bijapur — Robotics, AI & Data Science Lab proposal (HTML for PDF) + internal costing."""
import html, sys
from items import SECTIONS, TIER_NAMES, CSL_ADDON_COST, ANNUAL_COST
import art, base64, glob, os

SHOW_PARTNERS = True
PARTNERS = [("stempedia", "STEMpedia"), ("robocraze", "Robocraze"), ("robu", "Robu.in"), ("avishkaar", "Avishkaar"), ("grobots", "Grobots")]

def data_uri(path):
    ext = os.path.splitext(path)[1].lower().lstrip(".")
    mime = {"svg": "image/svg+xml", "jpg": "image/jpeg", "jpeg": "image/jpeg"}.get(ext, "image/" + ext)
    return f"data:{mime};base64," + base64.b64encode(open(path, "rb").read()).decode()

def find_asset(folder, key):
    hits = sorted(glob.glob(f"assets/{folder}/{key}.*"))
    return data_uri(hits[0]) if hits else None

def partners_block():
    if not SHOW_PARTNERS:
        return ""
    cells = []
    for key, name in PARTNERS:
        img = find_asset("partners", key)
        cells.append(f'<div class="pt"><img src="{img}" alt="{name}"></div>' if img else f'<div class="pt"><span>{name}</span></div>')
    prods = sorted(glob.glob("assets/products/*.*"))[:4]
    prow = "".join(f'<figure><img src="{data_uri(f)}"><figcaption>{os.path.splitext(os.path.basename(f))[0].split("_",1)[-1].replace("-"," ")}</figcaption></figure>' for f in prods)
    return (f'<div class="partners"><div class="card-h">Our technology partners</div>'
            f'<p>Kits and components come from established Indian makers of STEM, robotics and AI hardware, with genuine parts and manufacturer warranty.</p>'
            f'<div class="pt-row">{"".join(cells)}</div>' + (f'<div class="prod-row">{prow}</div>' if prow else '') + '</div>')

COMPANY = "CampusChamp"
SCHOOL = "B M Patil School, Bijapur"
QUOTE_NO = "CC/RAD/2026-27/002"
QUOTE_DATE = "29 December 2026"
VALID_TILL = "28 January 2027"
# Student-wise pricing, incl. GST. Students = classes covered x 40.
STUDENTS = {1: 240, 2: 320, 3: 320}
STU_CLASSES = {1: "Classes 3–8", 2: "Classes 3–10", 3: "Classes 3–10"}
# One flat price per student per year, the same every year, on a 3-year plan.
TERM = 3
FLAT = {1: 650, 2: 950, 3: 1800}                 # lab fee, paid by the school
# Textbooks billed separately (collected with the school's book list), incl. GST.
BOOK_JR, BOOK_SR = 299, 349                       # Classes 3–8, Classes 9–10
BOOK_STU = {1: (240, 0), 2: (240, 80), 3: (240, 80)}   # internal only: (Classes 3–8, Classes 9–10)
BOOK_REV = {t: BOOK_JR * BOOK_STU[t][0] + BOOK_SR * BOOK_STU[t][1] for t in (1, 2, 3)}
PS_Y1 = FLAT                                      # per student, Year 1
PS_YR = FLAT                                      # per student, every year after (unchanged)
PRICE = {t: PS_Y1[t] * STUDENTS[t] for t in (1, 2, 3)}
ANNUAL = {t: PS_YR[t] * STUDENTS[t] for t in (1, 2, 3)}
ADDON_STU, ADDON_PS, ADDON_PSA = 200, 325, 325    # Composite Skill Lab add-on, Classes 6–10
ADDON, ADDON_ANNUAL = ADDON_PS * ADDON_STU, ADDON_PSA * ADDON_STU

def inr(n):
    s = str(int(n)); last3, rest = s[-3:], s[:-3]
    parts = []
    while len(rest) > 2:
        parts.insert(0, rest[-2:]); rest = rest[:-2]
    if rest: parts.insert(0, rest)
    return "₹" + ",".join(parts + [last3]) if parts else "₹" + last3

e = html.escape

def page_header(title, kicker):
    return f"""<div class="ph"><div class="brand"><span class="dot"></span>{COMPANY}</div><div class="phr">{SCHOOL} · {QUOTE_NO}</div></div>
    <div class="kicker">{e(kicker)}</div><h2>{e(title)}</h2>"""

def shown(items):
    return [it for it in items if it[5]]

def annex_block(letter, sec):
    tier, title, key, items = sec
    its = shown(items)
    rows = "".join(f"<tr><td class='num'>{i}</td><td class='it'>{e(a)}</td><td class='sp'>{e(b)}</td><td class='q'>{'1 per student' if (u == 'copies' and q == 40) else f'{q}&nbsp;{e(u)}'}</td></tr>"
                   for i, (a, b, q, u, _, _) in enumerate(its, 1))
    return f"""<div class="annex-block"><div class="annex-head {key}"><span class="tag">{letter}</span><div><div class="t1">{TIER_NAMES[tier][0]} tier{' and above' if tier < 3 else ''}</div><div class="t2">{e(title)}</div></div><div class="cnt">{len(its)} items</div></div>
    <table class="items"><thead><tr><th class='num'>#</th><th>Item</th><th>Specification</th><th class='q'>Quantity</th></tr></thead><tbody>{rows}</tbody></table></div>"""

n_items = {t: sum(len(shown(s[3])) for s in SECTIONS if s[0] <= t) for t in (1, 2, 3)}

# ------------------------------------------------------------------ content blocks
CURR = [
 ("Class 3", "Patterns, sequences and step-by-step instructions (algorithms), unplugged", "Floor robots: move, turn, follow a path", "Sorting and counting objects; picture graphs"),
 ("Class 4", "Loops and conditions with cards and floor robots", "Robot maze and debugging challenges", "Tally marks and bar graphs of class data"),
 ("Class 5", "Block coding in Scratch: animations and games", "Coding robots to solve tasks", "Class surveys; reading tables and charts"),
 ("Class 6", "What is AI? AI around us; Scratch projects", "Circuits, LEDs and switches; first robot car", "Collecting data; spreadsheet basics"),
 ("Class 7", "How machines learn from patterns; simple chatbots", "Sensors and Arduino; obstacle-avoiding robot", "Spreadsheet charts; mean, median, mode"),
 ("Class 8", "Image and voice recognition with simple AI tools; AI ethics", "Line-follower and Bluetooth robots; IoT basics", "Data science module: data cycle, charts, weather data"),
 ("Class 9", "AI project cycle; AI in data, vision and language", "IoT with ESP32; robotic arm", "Python basics; datasets; data visualisation"),
 ("Class 10", "Build and test an AI model; responsible AI; board project", "AI-camera robot; smart farm / smart city IoT", "Statistics and data storytelling; capstone with real data"),
]
curr_rows = "".join(
    f"<tr class='{'t2row' if c in ('Class 9','Class 10') else ''}'><td class='cls'>{c}</td><td>{e(a)}</td><td>{e(b)}</td><td>{e(d)}</td></tr>" for c, a, b, d in CURR)

PS = [
 ("A new curriculum from this year", "CBSE's Computational Thinking & AI curriculum starts in Classes 3–8 in 2026–27, and AI and Data Science are skill subjects in Classes 9–10.", "A lab and a class-by-class learning plan from Class 3 to Class 10, aligned to these CBSE changes."),
 ("Teachers new to AI and coding", "Without training, teachers avoid the lab and classes become theory only.", "Hands-on teacher training at installation, termly refreshers, termly visits and a helpdesk."),
 ("A confusing market of kits", "Expensive kits that do not match the curriculum, or toys that students outgrow in a month.", "Kits chosen to grow with students: floor robots for Class 3, Arduino and sensors for Class 6, AI cameras and IoT for Classes 9–10."),
 ("Data Science needs computers and data", "Students cannot learn data science from a textbook alone.", "AI-ready laptops (Advanced and Premium), weather-station data kits and ready datasets on the LMS."),
 ("No books or lesson plans", "Teachers must create activities for eight classes on their own.", "A student book for every class from 3 to 10, teacher's editions and lesson plans."),
 ("Safety", "Soldering, electricity and tools in a room used by young children.", "Safety kit, insulating mats, gloves and goggles, posters and safety procedures for every activity."),
 ("Showing results to parents", "Parents and management want to see what students can do.", "Annual tech exhibition support; robotics club and competition coaching in the Premium tier."),
 ("Keeping the lab running", "Components break, kits go missing and CBSE keeps updating the curriculum.", "A yearly plan: new books, LMS updates, training, visits and replacement of consumables."),
]
ps_rows = "".join(f"<tr><td class='c'>{e(a)}</td><td>{e(b)}</td><td>{e(c)}</td></tr>" for a, b, c in PS)

Y, N = "<span class='yes'>✓</span>", "<span class='no'>—</span>"
MATRIX = [
 ("Classes covered", "3–8", "3–10", "3–10"),
 ("Screen-free coding robots & CT kits (Classes 3–5)", Y, Y, Y),
 ("Electronics & robotics group sets", "4 sets", "4 sets", "8 sets"),
 ("Smart robot cars", "4", "4", "8"),
 ("AI vision cameras & voice modules", N, Y, Y),
 ("Robotic arms", N, "2", "2"),
 ("IoT kits (ESP32, ESP32-CAM)", N, Y, Y),
 ("Data Science kits (weather-station data logging)", N, Y, Y),
 ("AI-ready laptops", N, "3", "6"),
 ("3D printer", N, N, Y),
 ("Programmable nano drones & competition robotics kits", N, N, Y),
 ("Lab interiors: workstations, cabinets, themed walls", N, N, Y),
 ("Student books", "Classes 3–8", "Classes 3–10", "Classes 3–10"),
 ("LMS", "Core", "Core + AI & Data Science labs", "Core + AI & Data Science labs"),
 ("Teacher training", "2 days", "3 days", "3 days"),
 ("On-site support visits per year", "3", "3", "6"),
 ("Robotics club & competition coaching", N, N, Y),
 ("Safety kit, lab branding, exhibition support", Y, Y, Y),
 ("Total items supplied", str(n_items[1]), str(n_items[2]), str(n_items[3])),
]
mx_rows = "".join(f"<tr><td class='f'>{e(f)}</td><td>{a}</td><td class='rec'>{b}</td><td>{c}</td></tr>" for f, a, b, c in MATRIX)

letters = iter("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
annex = {t: "".join(annex_block(next(letters), s) for s in SECTIONS if s[0] == t) for t in (1, 2, 3)}

css = open("style.css").read() + open("extra.css").read() + open("apple.css").read()

doc = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Robotics, AI & Data Science Lab – {SCHOOL}</title><style>{css}</style></head><body>

<!-- P1: why now + challenge -->
<section class="page p1">
  <div class="hero">
    <div class="hero-top"><div class="brand"><span class="dot"></span>{COMPANY}</div>
      <div class="meta">Proposal No. <b>{QUOTE_NO}</b><br>Date: {QUOTE_DATE} · Valid till {VALID_TILL}</div></div>
    <div class="hero-kicker">Proposal · Prepared for the Principal and Management, {SCHOOL}</div>
    <h1>Robotics, AI &amp; Data Science Lab<br><span>Ready for CBSE's latest curriculum, from Class 3 to Class 10</span></h1>
    {art.hero_art()}
  </div>

  <div class="edu">
    <div class="edu-title">What has CBSE changed, and why does it matter now?</div>
    <div class="edu-grid">
      <div class="edu-item"><div class="ei-h">AI from Class 3, from this year</div><p>CBSE Circular Acad-15/2026 introduces a Computational Thinking &amp; AI curriculum for Classes 3–8 from the 2026–27 session, linked to Maths, Science and Social Science.</p></div>
      <div class="edu-item"><div class="ei-h">Coding, AI &amp; Data Science skills (6–8)</div><p>CBSE skill education for Classes 6–8 includes Coding, Artificial Intelligence and Data Science, taught through hands-on projects.</p></div>
      <div class="edu-item"><div class="ei-h">Board skill subjects (9–10)</div><p>Artificial Intelligence and Data Science are CBSE skill subjects in Classes 9–10, with practical work and projects.</p></div>
      <div class="edu-item"><div class="ei-h">Labs, not just classrooms</div><p>CBSE's Composite Skill Lab guidelines list robotics under "Machines &amp; Materials" and urge schools to build AI infrastructure in their labs.</p></div>
    </div>
  </div>

  <div class="sec-label dark">The challenge for the school</div>
  <div class="probs">
    <div class="pb"><div class="pb-i">{art.prob_icon(0)}<div class="pb-n">01</div></div><div><div class="pb-h">A new subject area, starting now</div><p>CT &amp; AI begins in Classes 3–8 this session, with AI and Data Science options in 9–10.</p></div></div>
    <div class="pb"><div class="pb-i">{art.prob_icon(1)}<div class="pb-n">02</div></div><div><div class="pb-h">Teachers new to AI and coding</div><p>Most teachers have never taught robotics, coding or data science.</p></div></div>
    <div class="pb"><div class="pb-i">{art.prob_icon(2)}<div class="pb-n">03</div></div><div><div class="pb-h">Too many kits, no clear plan</div><p>Vendors sell boxes of kits, not a learning path from Class 3 to Class 10.</p></div></div>
    <div class="pb"><div class="pb-i">{art.prob_icon(3)}<div class="pb-n">04</div></div><div><div class="pb-h">Labs go unused after a year</div><p>Parts break, teachers change, and the curriculum keeps moving.</p></div></div>
  </div>

  <div class="glance">
    <div><div class="gv">8</div><div class="gl">classes covered,<br>Class 3 to Class 10</div></div>
    <div><div class="gv">3</div><div class="gl">tiers to match<br>your budget</div></div>
    <div><div class="gv">87</div><div class="gl">items in the<br>Premium lab</div></div>
    <div><div class="gv">4 wks</div><div class="gl">from order to<br>a working lab</div></div>
  </div>
  <div class="answer">
    <div class="an-k">Our answer</div>
    <div class="an-h">One lab, one learning path from Class 3 to Class 10, and a partner who runs it with you.</div>
    <p>{COMPANY} plans, equips, trains and supports a Robotics, AI &amp; Data Science Lab for {SCHOOL}: the right kits for every age, a book for every class, an LMS, teacher training and year-round support. Choose from three tiers to match your budget and ambition.</p>
  </div>

</section>

<!-- P2: in simple words + class-by-class -->
<section class="page">
  {page_header("What these terms mean, in simple words", "Understanding the new curriculum")}
  <div class="gloss">
    <div class="g">{art.icon("ct")}<div class="g-h">Computational Thinking</div><p>Solving problems step by step, the way a computer would: breaking a task into steps, spotting patterns and writing clear instructions. Starts unplugged, with puzzles and floor robots.</p></div>
    <div class="g">{art.icon("code")}<div class="g-h">Coding</div><p>Writing those instructions for a computer or robot. Young students use colourful blocks (Scratch); older students move to Arduino and Python.</p></div>
    <div class="g">{art.icon("robot")}<div class="g-h">Robotics</div><p>Building machines that sense and move: robot cars that follow lines, avoid obstacles or are controlled from a phone, and robotic arms.</p></div>
    <div class="g">{art.icon("ai")}<div class="g-h">Artificial Intelligence (AI)</div><p>Teaching computers to recognise faces, objects and voices, and make simple decisions. Students train small AI models and learn to use AI responsibly.</p></div>
    <div class="g">{art.icon("data")}<div class="g-h">Data Science</div><p>Collecting information, organising it in tables, turning it into charts and finding answers. Students log real weather data from their own school.</p></div>
    <div class="g">{art.icon("iot")}<div class="g-h">IoT (Internet of Things)</div><p>Connecting sensors to the internet: a garden that waters itself, or a classroom that reports its temperature to a phone.</p></div>
  </div>

  <div class="sec-label dark">What CBSE expects at each stage</div>
  <table class="comp stage"><thead><tr><th>Stage</th><th>What CBSE now expects</th><th>What students do in our lab</th></tr></thead><tbody>
    <tr><td class="req">Classes 3–5</td><td>Computational Thinking &amp; AI curriculum (from 2026–27), linked to Maths, Science and Social Science</td><td>Unplugged puzzles, screen-free coding robots, block coding in Scratch</td></tr>
    <tr><td class="req">Classes 6–8</td><td>CT &amp; AI curriculum, plus skill education in Coding, AI and Data Science through projects</td><td>Circuits, Arduino, sensors and robot cars; first AI tools; data collection and charts</td></tr>
    <tr><td class="req">Classes 9–10</td><td>Artificial Intelligence and Data Science as skill subjects, with practical files and projects</td><td>IoT, AI vision, robotic arms, Python and real datasets; board-project guidance</td></tr>
  </tbody></table>
  <div class="callout">CBSE updates these programmes often. Every year we review the latest CBSE circulars and update the books and LMS, so the school always stays current.</div>
</section>

<!-- P3: problem -> solution -->
<section class="page">
  {page_header("Every challenge, solved", "The problem and our solution")}
  <p class="lead">A robotics and AI lab is not just equipment. It is a new subject from Class 3 to Class 10. Here is what schools usually struggle with, and how {COMPANY} removes each problem.</p>
  <table class="ps"><thead><tr><th>The challenge</th><th>What it means for the school</th><th>How {COMPANY} solves it</th></tr></thead><tbody>{ps_rows}</tbody></table>
</section>

<!-- P4: learning journey -->
<section class="page">
  {page_header("A learning journey from Class 3 to Class 10", "Our solution · programme design")}
  <p class="lead">Students build skills year on year across three strands. Each year ends with projects they can show at the school's tech exhibition.</p>
  {art.journey_art()}
  <table class="curr journey"><thead><tr><th>Class</th><th class="ctc">Computational Thinking &amp; AI</th><th class="elec">Robotics &amp; Electronics</th><th class="dsc">Data Science</th></tr></thead><tbody>{curr_rows}</tbody></table>
  <div class="fine">Classes 3–8 are covered in every tier. Classes 9–10 (shaded) are covered in the Advanced and Premium tiers. For Classes 9–10, the school can offer Artificial Intelligence or Data Science as the CBSE skill subject; our books cover both.</div>
  <div class="two">
    <div class="card"><div class="card-h">What the school gains</div><ul>
      <li>Ready for CBSE's CT &amp; AI curriculum from this session</li>
      <li>A showcase lab for parents, visitors and admissions</li>
      <li>Trained teachers with books and lesson plans</li>
      <li>Student projects for exhibitions and competitions</li></ul></div>
    <div class="card"><div class="card-h">What students gain</div><ul>
      <li>Problem-solving and logical thinking from Class 3</li>
      <li>Real coding, robotics and AI skills</li>
      <li>Data skills that every future career needs</li>
      <li>Confidence to build, test and present ideas</li></ul></div>
  </div>
</section>

<!-- P5: implementation -->
<section class="page">
  {page_header("From order to a working lab in 4 weeks", "Our solution · implementation")}
  <div class="timeline">
    <div class="tl-step"><div class="tl-w">Week 1</div><div class="tl-t">Kick-off</div><div class="tl-d">Order and advance received; site visit to plan the room, power points and computer set-up.</div></div>
    <div class="tl-step"><div class="tl-w">Week 2–3</div><div class="tl-t">Supply</div><div class="tl-d">Kits, robots, laptops and safety items dispatched; books printed; LMS accounts created.</div></div>
    <div class="tl-step"><div class="tl-w">Week 3</div><div class="tl-t">Installation</div><div class="tl-d">Lab arranged and labelled; software installed; charts and safety corner put up.</div></div>
    <div class="tl-step"><div class="tl-w">Week 4</div><div class="tl-t">Training</div><div class="tl-d">Teacher training, demo classes, and inventory hand-over certificate.</div></div>
    <div class="tl-step"><div class="tl-w">Ongoing</div><div class="tl-t">Support</div><div class="tl-d">Termly visits and refreshers, helpdesk, exhibition support, yearly review.</div></div>
  </div>
  <div class="two">
    <div class="card"><div class="card-h">Our support commitment</div>
      <table class="sla"><tr><td>Helpdesk</td><td>Phone, WhatsApp and email on school days</td></tr>
      <tr><td>Response</td><td>Within 1 working day</td></tr>
      <tr><td>On-site visits</td><td>3 per year (6 in Premium)</td></tr>
      <tr><td>Refresher training</td><td>One online session per term</td></tr>
      <tr><td>Warranty</td><td>6 months on electronic modules and robotics kits against manufacturing defects; laptops and 3D printer as per manufacturer warranty</td></tr>
      <tr><td>Hand-over</td><td>Signed inventory register and completion certificate</td></tr></table></div>
    <div class="card"><div class="card-h">Safety, built in</div><ul>
      <li>Fire extinguisher and first-aid box at the entrance</li>
      <li>Insulating mats at electronics benches</li>
      <li>Gloves and goggles for soldering and tool work</li>
      <li>Soldering only from Class 7, under supervision</li>
      <li>Laminated safety posters and safety procedures in the teacher handbook</li></ul></div>
  </div>
  <div class="layout">
    {art.lab_plan()}
    <div class="lay-t"><div class="card-h">How your lab is laid out</div>
      <p>We plan the room with you at the site visit. A typical 400 sq ft lab has five zones:</p>
      <ul><li><b>Robotics benches:</b> four group tables, so a full class works in small groups</li>
      <li><b>AI &amp; Data corner:</b> laptops, AI cameras and data kits (Advanced and Premium)</li>
      <li><b>Junior zone:</b> floor robots and coding mats for Classes 3–5</li>
      <li><b>Storage:</b> labelled kit boxes and an issue/return register</li>
      <li><b>Safety corner:</b> by the door, with extinguisher, first aid and posters</li></ul></div>
  </div>
</section>

<!-- P6: features: tiers compared -->
<section class="page">
  {page_header("Choose the lab that fits your school", "Features · three tiers")}
  <div class="tiers">
    <div class="tier t1">{art.tier_art(1)}<div class="tr-k">Tier 1 · {TIER_NAMES[1][0]}</div><div class="tr-n">{TIER_NAMES[1][1]}</div><div class="tr-c">{TIER_NAMES[1][2]}</div><p>Everything needed for CBSE's CT &amp; AI curriculum and robotics in Classes 3–8, using the school's computer lab.</p></div>
    <div class="tier t2"><div class="badge">Recommended</div>{art.tier_art(2)}<div class="tr-k">Tier 2 · {TIER_NAMES[2][0]}</div><div class="tr-n">{TIER_NAMES[2][1]}</div><div class="tr-c">{TIER_NAMES[2][2]}</div><p>Adds AI-ready laptops, AI vision, IoT, robotic arms and Data Science kits, plus books for Classes 9–10.</p></div>
    <div class="tier t3">{art.tier_art(3)}<div class="tr-k">Tier 3 · {TIER_NAMES[3][0]}</div><div class="tr-n">{TIER_NAMES[3][1]}</div><div class="tr-c">{TIER_NAMES[3][2]}</div><p>A complete showcase lab: double the kits, 3D printer, drones, interiors, robotics club and competitions.</p></div>
  </div>
  <table class="matrix"><thead><tr><th>Feature</th><th>Foundation</th><th class="rec">Advanced</th><th>Premium</th></tr></thead><tbody>{mx_rows}</tbody></table>
</section>

<!-- P7: features detail -->
<section class="page">
  {page_header("What makes the programme complete", "Features")}
  <div class="grid2">
    <div class="card feat"><div class="card-h">Books for every class</div><ul>
      <li>Full-colour student books for Classes 3–8 (and 9–10 in Advanced and Premium)</li>
      <li>Step-by-step activities and projects with photos and safety notes</li>
      <li>Portfolio pages for project-based assessment</li>
      <li>Teacher's editions with answers, rubrics and lesson plans</li>
      <li>A copy for every student, with new copies every year (billed separately)</li></ul></div>
    <div class="card feat"><div class="card-h">Learning Management System (LMS)</div><ul>
      <li>Video lessons and project walkthroughs</li>
      <li>Block-coding and Python activities, quizzes and worksheets</li>
      <li>AI tools, datasets and simulations (Advanced and Premium)</li>
      <li>Digital project portfolios and teacher dashboard</li>
      <li>Updated every year to the latest CBSE changes</li></ul></div>
    <div class="card feat"><div class="card-h">Teacher training &amp; support</div><ul>
      <li>2-day on-site onboarding (3 days in Advanced and Premium)</li>
      <li>One online refresher every term</li>
      <li>Termly on-site visits and a helpdesk on school days</li>
      <li>Class 10 AI / Data Science project guidance (Advanced and Premium)</li>
      <li>Annual tech exhibition support</li></ul></div>
    <div class="card feat"><div class="card-h">Kits that grow with students</div><ul>
      <li>Classes 3–5: screen-free coding robots, CT puzzle kits, Scratch</li>
      <li>Classes 6–8: Arduino, sensors, motors, robot cars</li>
      <li>Classes 9–10: ESP32 IoT, AI vision cameras, robotic arms, data loggers</li>
      <li>Premium: 3D printer, nano drones, competition robotics kits</li>
      <li>Every practical runs in small groups, so every student builds</li></ul></div>
  </div>
  <div class="callout green"><b>Also a CBSE Composite Skill Lab?</b> This lab covers the "Machines &amp; Materials" form of work. CBSE also requires a Composite Skill Lab covering Life Forms and Human Services. We can add Agriculture &amp; Gardening and Banking &amp; Finance kits to make it one complete lab; see the optional add-on on the commercial page.</div>
  {partners_block()}
</section>

<!-- ANNEXURES -->
<section class="page annex">
  {page_header("Annexure A: Items in the Foundation tier", "Features · detailed scope")}
  <p class="lead">These items are included in <b>all three tiers</b>. Quantities are sized for a full class working in four groups; the lab is shared by all sections. Foundation total: <b>{n_items[1]} items</b>.</p>
  {annex[1]}
</section>
<section class="page annex">
  {page_header("Annexure B: Added in the Advanced tier", "Features · detailed scope")}
  <p class="lead">Included in the <b>Advanced and Premium</b> tiers, in addition to Annexure A. Advanced total: <b>{n_items[2]} items</b>.</p>
  {annex[2]}
</section>
<section class="page annex">
  {page_header("Annexure C: Added in the Premium tier", "Features · detailed scope")}
  <p class="lead">Included in the <b>Premium</b> tier only, in addition to Annexures A and B. Premium total: <b>{n_items[3]} items</b>.</p>
  {annex[3]}
</section>

<!-- COMMERCIALS -->
<section class="page">
  {page_header("Commercial proposal", "Investment")}
  <p class="lead">One simple price per student per year, the same every year: no large set-up bill and no price rise later. The lab fee covers kits, LMS, teacher's editions, installation, training, support and yearly upgrades. Student textbooks are billed separately.</p>
  <div class="prices3">
    <div class="pc"><div class="pc-k">Tier 1 · {TIER_NAMES[1][0]}</div><div class="pc-n">{TIER_NAMES[1][1]}</div><div class="pc-v">{inr(FLAT[1])}<span class="per"> per student per year</span></div><div class="pc-s">Same price every year</div><div class="pc-t">All students of {STU_CLASSES[1]}, every section</div><div class="pc-c">Years 1, 2 and 3 · {n_items[1]} items</div><div class="pc-b">+ textbook {inr(BOOK_JR)} per student</div></div>
    <div class="pc rec"><div class="badge">Recommended</div><div class="pc-k">Tier 2 · {TIER_NAMES[2][0]}</div><div class="pc-n">{TIER_NAMES[2][1]}</div><div class="pc-v">{inr(FLAT[2])}<span class="per"> per student per year</span></div><div class="pc-s">Same price every year</div><div class="pc-t">All students of {STU_CLASSES[2]}, every section</div><div class="pc-c">Years 1, 2 and 3 · {n_items[2]} items</div><div class="pc-b">+ textbook {inr(BOOK_JR)} / {inr(BOOK_SR)} per student</div></div>
    <div class="pc"><div class="pc-k">Tier 3 · {TIER_NAMES[3][0]}</div><div class="pc-n">{TIER_NAMES[3][1]}</div><div class="pc-v">{inr(FLAT[3])}<span class="per"> per student per year</span></div><div class="pc-s">Same price every year</div><div class="pc-t">All students of {STU_CLASSES[3]}, every section</div><div class="pc-c">Years 1, 2 and 3 · {n_items[3]} items</div><div class="pc-b">+ textbook {inr(BOOK_JR)} / {inr(BOOK_SR)} per student</div></div>
  </div>
  <div class="callout book"><b>Textbooks, billed separately:</b> {inr(BOOK_JR)} per student per year for Classes 3–8 and {inr(BOOK_SR)} for Classes 9–10. A new full-colour book for every student each year, added to the school's book list. Every student in the classes covered receives the book, as the lessons are taught from it.</div>
  <div class="two tight">
    <div class="card"><div class="card-h">Every year includes</div><ul>
      <li>Year 1: the complete lab set-up, installation and teacher training</li>
      <li>Teacher's editions and lesson plans for every teacher</li>
      <li>LMS renewal with yearly CBSE updates</li>
      <li>Refresher training and onboarding of any new teacher</li>
      <li>On-site visits, helpdesk, and new consumables and projects every year</li></ul></div>
    <div class="card"><div class="card-h">Optional add-on: complete CBSE Composite Skill Lab</div>
      <p>Add <b>Agriculture &amp; Gardening</b> and <b>Banking &amp; Finance</b> kits, book units and training, so the same lab meets CBSE's Composite Skill Lab mandate across all three forms of work.</p>
      <table class="sla"><tr><td>Price</td><td><b>{inr(ADDON_PS)}</b> per student per year, same every year</td></tr><tr><td>Covers</td><td>All students of Classes 6–10</td></tr></table></div>
  </div>
  <div class="tight">
    <div class="card"><div class="card-h">To be provided by the school</div><ul class="cols2">
      <li>A room of about 400 sq ft with lights, fans and power points</li>
      <li>Tables and chairs (included in Premium)</li>
      <li>Access to the computer lab for coding classes, and internet</li>
      <li>Teacher(s) to attend training and run classes</li></ul></div>
  </div>
  <div class="fine">References: CBSE Circular Acad-15/2026 (Computational Thinking &amp; AI curriculum, Classes 3–8); CBSE Skill Education curriculum (Artificial Intelligence, Data Science); CBSE Circular Skill-75/2024 and Guidelines for Setting Up Composite Skill Lab; NEP 2020; NCF-SE 2023.</div>
</section>

<!-- ACCEPTANCE -->
<section class="page accept">
  {page_header("Acceptance", "Next steps")}
  <div class="tight">
    <div class="card"><div class="card-h">Payment terms</div>
      <table class="sla"><tr><td>Plan</td><td>{TERM}-year programme, renewable at the same per-student price</td></tr>
      <tr><td>Year 1</td><td>50% with order · 40% on delivery &amp; installation · 10% after teacher training</td></tr>
      <tr><td>Years 2 &amp; 3</td><td>100% at the start of each academic year (April)</td></tr>
      <tr><td>Ownership</td><td>Lab equipment passes to the school after the Year 3 payment</td></tr>
      <tr><td>Taxes</td><td>All prices are inclusive of GST</td></tr>
      <tr><td>Validity</td><td>Valid till {VALID_TILL}</td></tr></table></div>

  </div>
  <div class="fine">Billing is on the actual number of students enrolled in the classes covered, across all sections, confirmed at the start of each academic year. Delivery within 4 weeks of order and advance.</div>
  <div class="choose"><div class="ch-h">Selected option (please tick)</div>
    <div class="ch-row"><span class="box"></span>Tier 1 · Foundation · {inr(FLAT[1])} per student per year</div>
    <div class="ch-row"><span class="box"></span>Tier 2 · Advanced · {inr(FLAT[2])} per student per year <i>(recommended)</i></div>
    <div class="ch-row"><span class="box"></span>Tier 3 · Premium · {inr(FLAT[3])} per student per year</div>
    <div class="ch-row"><span class="box"></span>Add-on · Complete CBSE Composite Skill Lab · {inr(ADDON_PS)} per student per year</div>
    <div class="ch-row note">Textbooks for every student in the classes covered · {inr(BOOK_JR)} per student per year (Classes 3–8) · {inr(BOOK_SR)} (Classes 9–10)</div></div>
  <ol class="steps">
    <li><b>Confirm</b> by ticking an option and signing below, or issue an order quoting <b>{QUOTE_NO}</b>.</li>
    <li><b>Advance:</b> release 50% of the Year 1 amount to begin supply, under a {TERM}-year programme agreement.</li>
    <li><b>Site visit:</b> our team visits within one week to plan the lab.</li>
    <li><b>Go live:</b> the lab is installed and teachers are trained within 4 weeks.</li>
  </ol>
  <div class="sign">
    <div class="sg"><div class="sg-h">For {SCHOOL}</div><div class="line"></div><div class="sg-l">Name &amp; designation</div><div class="line"></div><div class="sg-l">Signature, date &amp; school seal</div></div>
    <div class="sg"><div class="sg-h">For {COMPANY}</div><div class="line"></div><div class="sg-l">Authorised signatory</div><div class="line"></div><div class="sg-l">Signature &amp; date</div></div>
  </div>
  <div class="thanks">Thank you for considering {COMPANY}.<br><span>Let's prepare every student at {SCHOOL} for an AI-powered future.</span></div>

</section>
</body></html>"""

open(sys.argv[1], "w").write(doc)

# ------------------------------------------------------------------ internal costing workbook
if len(sys.argv) > 2:
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill
    wb = Workbook(); ws = wb.active; ws.title = "Internal Costing"
    A = Font(name="Arial"); B = Font(name="Arial", bold=True); BL = Font(name="Arial", color="0000FF")
    money = '"₹"#,##0;("₹"#,##0);"-"'
    ws.append(["INTERNAL ONLY: estimated costs before GST. Blue = estimates, replace with vendor quotes."])
    ws["A1"].font = B
    ws.append(["Tier added", "Section", "Item", "Qty", "Unit cost (₹, est.)", "Cost (₹)", "Shown to school"])
    for c in ws[2]: c.font = B; c.fill = PatternFill("solid", fgColor="DDEBF7")
    r = 3
    for t, title, _, items in SECTIONS:
        for a, b, q, u, cost, sh in items:
            ws.append([t, title, a, q, cost, f"=D{r}*E{r}", "Yes" if sh else "No"])
            ws.cell(row=r, column=4).font = BL; ws.cell(row=r, column=5).font = BL
            ws.cell(row=r, column=5).number_format = money; ws.cell(row=r, column=6).number_format = money
            r += 1
    last = r - 1
    r += 1
    ws.cell(row=r, column=2, value="GST rate").font = B; ws.cell(row=r, column=3, value=0.18).font = BL; ws.cell(row=r, column=3).number_format = "0%"
    gst = f"$C${r}"; r += 2
    hdr = ["Summary", "Cumulative cost (₹)", "Year 1 price incl. GST (₹)", "Price before GST (₹)", "Gross profit (₹)", "Margin on cost", "Per student (₹)", "Students"]
    for i, h in enumerate(hdr, 1):
        ws.cell(row=r, column=i, value=h).font = B
    r += 1
    for t in (1, 2, 3):
        ws.cell(row=r, column=1, value=f"Tier {t} · {TIER_NAMES[t][0]}")
        ws.cell(row=r, column=2, value=f'=SUMIF($A$3:$A${last},"<="&{t},$F$3:$F${last})').number_format = money
        ws.cell(row=r, column=7, value=PS_Y1[t]).font = BL; ws.cell(row=r, column=8, value=STUDENTS[t]).font = BL
        ws.cell(row=r, column=3, value=f"=G{r}*H{r}").number_format = money
        ws.cell(row=r, column=4, value=f"=C{r}/(1+{gst})").number_format = money
        ws.cell(row=r, column=5, value=f"=D{r}-B{r}").number_format = money
        ws.cell(row=r, column=6, value=f"=IF(B{r}=0,0,E{r}/B{r})").number_format = "0.0%"
        r += 1
    r += 1
    for i, h in enumerate(["Year 2+ (per year)", "Est. delivery cost (₹)", "Annual price incl. GST (₹)", "Price before GST (₹)", "Gross profit (₹)", "Margin on cost", "Per student (₹)", "Students"], 1):
        ws.cell(row=r, column=i, value=h).font = B
    r += 1
    rows = [(f"Tier {t} · {TIER_NAMES[t][0]}", ANNUAL_COST[t], PS_YR[t], STUDENTS[t]) for t in (1, 2, 3)] + [("Composite Skill Lab add-on (Year 1)", CSL_ADDON_COST, ADDON_PS, ADDON_STU)]
    for name, cost, ps, stu in rows:
        ws.cell(row=r, column=1, value=name)
        c = ws.cell(row=r, column=2, value=cost); c.font = BL; c.number_format = money
        ws.cell(row=r, column=7, value=ps).font = BL; ws.cell(row=r, column=8, value=stu).font = BL
        ws.cell(row=r, column=3, value=f"=G{r}*H{r}").number_format = money
        ws.cell(row=r, column=4, value=f"=C{r}/(1+{gst})").number_format = money
        ws.cell(row=r, column=5, value=f"=D{r}-B{r}").number_format = money
        ws.cell(row=r, column=6, value=f"=IF(B{r}=0,0,E{r}/B{r})").number_format = "0.0%"
        r += 1
    r += 1
    for i, h in enumerate(["3-year view", "Set-up + 2 yrs delivery cost (₹)", "3-yr revenue incl. GST (₹)", "3-yr revenue before GST (₹)", "3-yr gross profit (₹)", "Margin on cost", "Year 1 cash gap before GST (₹)"], 1):
        ws.cell(row=r, column=i, value=h).font = B
    r += 1
    for t in (1, 2, 3):
        ws.cell(row=r, column=1, value=f"Tier {t} · {TIER_NAMES[t][0]}")
        ws.cell(row=r, column=2, value=f'=SUMIF($A$3:$A${last},"<="&{t},$F$3:$F${last})+{TERM-1}*{ANNUAL_COST[t]}').number_format = money
        ws.cell(row=r, column=3, value=f"={TERM}*{PRICE[t]}").number_format = money
        ws.cell(row=r, column=4, value=f"=C{r}/(1+{gst})").number_format = money
        ws.cell(row=r, column=5, value=f"=D{r}-B{r}").number_format = money
        ws.cell(row=r, column=6, value=f"=IF(B{r}=0,0,E{r}/B{r})").number_format = "0.0%"
        ws.cell(row=r, column=7, value=f'={PRICE[t]}/(1+{gst})-SUMIF($A$3:$A${last},"<="&{t},$F$3:$F${last})').number_format = money
        r += 1
    r += 1
    for i, h in enumerate(["Textbooks (billed separately, per year)", "Students, Classes 3–8", "Students, Classes 9–10", "Book revenue incl. GST (₹)", "Book revenue before GST (₹)", "3-yr lab + book revenue before GST (₹)", "3-yr gross profit incl. books (₹)", "Margin on cost"], 1):
        ws.cell(row=r, column=i, value=h).font = B
    r += 1
    ws.cell(row=r, column=1, value="Book price, Classes 3–8 (₹)"); ws.cell(row=r, column=2, value=BOOK_JR).font = BL
    ws.cell(row=r, column=3, value="Book price, Classes 9–10 (₹)"); ws.cell(row=r, column=4, value=BOOK_SR).font = BL
    ws.cell(row=r, column=5, value="GST on books (check with accountant)"); ws.cell(row=r, column=6, value=0).font = BL; ws.cell(row=r, column=6).number_format = "0%"
    bj, bs, bg = f"$B${r}", f"$D${r}", f"$F${r}"; r += 1
    v3 = r - 6  # first row of the 3-year view
    for t in (1, 2, 3):
        ws.cell(row=r, column=1, value=f"Tier {t} · {TIER_NAMES[t][0]}")
        ws.cell(row=r, column=2, value=BOOK_STU[t][0]).font = BL; ws.cell(row=r, column=3, value=BOOK_STU[t][1]).font = BL
        ws.cell(row=r, column=4, value=f"=B{r}*{bj}+C{r}*{bs}").number_format = money
        ws.cell(row=r, column=5, value=f"=D{r}/(1+{bg})").number_format = money
        vr = v3 + t - 1
        ws.cell(row=r, column=6, value=f"=D{vr}+{TERM}*E{r}").number_format = money
        ws.cell(row=r, column=7, value=f"=F{r}-B{vr}").number_format = money
        ws.cell(row=r, column=8, value=f"=IF(B{vr}=0,0,G{r}/B{vr})").number_format = "0.0%"
        r += 1
    ws.cell(row=r, column=1, value="Book printing cost is already inside the item and yearly delivery costs above, so it is not counted twice.")
    for row in ws.iter_rows():
        for c in row:
            if c.font.name != "Arial":
                c.font = Font(name="Arial", bold=c.font.bold, color=c.font.color)
    for col, w in zip("ABCDEFGH", [22, 44, 40, 14, 20, 20, 16, 12]):
        ws.column_dimensions[col].width = w
    wb.save(sys.argv[2])

print("items", n_items)
