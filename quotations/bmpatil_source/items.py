"""Item data for the B M Patil Robotics, AI & Data Science Lab proposal.

Each item: (item, specification, qty, unit, est_unit_cost_inr, shown_to_school)
unit costs are internal estimates (before GST) used only for the costing sheet.
Tiers are cumulative: Tier 2 = Tier 1 + Tier 2 additions; Tier 3 = Tier 2 + Tier 3 additions.
"""

TIER_NAMES = {
    1: ("Foundation", "Robotics & Coding Lab", "Classes 3–8"),
    2: ("Advanced", "Robotics, AI & Data Science Lab", "Classes 3–10"),
    3: ("Premium", "Future-Ready Innovation Lab", "Classes 3–10, two batches at once"),
}

# (tier, section_title, key, items)
SECTIONS = [
 (1, "Computational Thinking & Early Coding (Classes 3–5)", "ct", [
  ("Screen-free coding robots", "Programmable floor robots with direction buttons, for sequencing and loops", 4, "nos.", 4500, True),
  ("Coding mats & challenge cards", "Grid mats with sequencing, loop and debugging challenge cards", 4, "sets", 600, True),
  ("Unplugged computational-thinking kit", "Pattern, sorting, sequencing and logic puzzles for group play", 1, "set", 3000, True),
  ("Block-coding software", "Scratch / mBlock, installed on school computers", 1, "set-up", 0, True),
 ]),
 (1, "Electronics & Robotics Group Sets (Classes 6–8)", "elec", [
  ("Arduino UNO–compatible board", "ATmega328P, with USB cable and case", 4, "nos.", 450, True),
  ("Breadboard", "400-point, solderless", 4, "nos.", 70, True),
  ("Sensor pack", "Temperature & humidity, IR, PIR motion, ultrasonic, soil moisture, gas and light sensors", 4, "packs", 750, True),
  ("LCD display", "16 × 2 with I2C interface", 4, "nos.", 220, True),
  ("Motor driver", "L298 dual H-bridge", 4, "nos.", 180, True),
  ("DC gear motors", "Pair, 12 V, 150 RPM", 4, "pairs", 300, True),
  ("Servo motor", "Metal gear", 4, "nos.", 250, True),
  ("Relay module", "5 V, 2-channel", 4, "nos.", 120, True),
  ("Component pack", "Buzzers, LEDs, switches, potentiometers, transistors, diodes, capacitors", 4, "packs", 400, True),
  ("DC power adapter", "12 V, 2 A", 4, "nos.", 200, True),
  ("Digital multimeter", "Voltage, current, resistance", 4, "nos.", 550, True),
  ("Soldering kit", "15–30 W iron, stand, desoldering pump, flux, wick, solder (Class 7 onwards)", 4, "sets", 900, True),
  ("Soldering helping hand", "Clamps, LED light, magnifier", 4, "nos.", 450, True),
  ("Hot glue gun", "With glue sticks", 4, "nos.", 250, True),
  ("Pliers & wire-stripper set", "Long-nose pliers, cutter, wire stripper", 4, "sets", 350, True),
  ("Screwdriver set", "40-piece multi-bit", 4, "sets", 350, True),
  ("Hand tool kit with mini drill", "Hammer, hex keys, spanners, knife, mini drill", 2, "sets", 3500, True),
 ]),
 (1, "Robotics Kits", "elec", [
  ("Smart robot car kit", "2WD chassis, geared motors, wheels, battery holder, switch", 4, "kits", 1200, True),
  ("Line-follower sensor array", "5-channel IR", 4, "nos.", 250, True),
  ("Bluetooth module", "HC-05, for mobile-controlled robots", 4, "nos.", 250, True),
  ("Rechargeable cells", "18650 Li-ion, 8 cells with 2 smart chargers", 1, "set", 1800, True),
  ("Robot build cards", "Step-by-step cards: line follower, obstacle avoider, Bluetooth car", 1, "set", 500, True),
 ]),
 (1, "Components & Consumables", "elec", [
  ("Jumper wires", "Male–male, male–female, female–female", 240, "nos.", 2, True),
  ("LEDs", "5 mm, assorted colours", 80, "nos.", 2, True),
  ("Resistor kit", "600 pcs, 20 values, labelled", 2, "kits", 300, True),
  ("General-purpose PCB", "140 × 90 mm", 16, "nos.", 25, True),
  ("Hook-up wire", "Red & black, 100 m each", 2, "sets", 600, True),
  ("9 V rechargeable batteries", "With chargers and battery clips", 1, "set", 1600, True),
  ("Prototyping craft set", "Cardboard, chart paper, A4 ream, sandpaper, cutters", 1, "set", 1200, True),
 ]),
 (1, "Safety & Lab Identity", "safe", [
  ("Fire extinguisher", "ABC type, 2 kg, with wall mount", 1, "no.", 1800, True),
  ("First-aid box", "Fully stocked", 1, "no.", 800, True),
  ("Insulating rubber mats", "For electronics benches", 8, "nos.", 600, True),
  ("Safety gloves & goggles", "15 pairs each, for soldering and tool work", 15, "sets", 220, True),
  ("Safety posters", "A3 laminated: electrical, soldering, tool safety", 1, "set", 800, True),
  ("Lab name board", "“Robotics, AI & Data Science Lab” with school name", 1, "no.", 3000, True),
  ("Concept wall charts", "Computational thinking, AI, robotics and data cycle charts", 1, "set", 2500, True),
  ("Labelled storage & inventory register", "Kit boxes with labels; issue/return register", 1, "set", 2000, True),
 ]),
 (1, "Books, LMS & Teacher Resources", "res", [
  ("Student workbook – Class 3", "Computational Thinking & AI activities, full colour", 40, "copies", 75, True),
  ("Student workbook – Class 4", "Computational Thinking & AI activities, full colour", 40, "copies", 75, True),
  ("Student workbook – Class 5", "Computational Thinking, AI & block coding", 40, "copies", 75, True),
  ("Student book – Class 6", "AI, coding & robotics projects", 40, "copies", 75, True),
  ("Student book – Class 7", "AI, coding & robotics projects", 40, "copies", 75, True),
  ("Student book – Class 8", "AI, robotics & Data Science module", 40, "copies", 75, True),
  ("Teacher's editions", "One per class, with answers and assessment rubrics", 6, "copies", 200, True),
  ("Teacher handbook", "Lesson plans, lab safety SOPs, exhibition guide", 1, "set", 500, True),
  ("LMS – school licence", "Videos, coding activities, quizzes, project portfolios; 1 year", 1, "licence", 15000, True),
  ("Content development (amortised)", "Internal only", 1, "lot", 30000, False),
 ]),
 (1, "Installation, Training & Support", "res", [
  ("Delivery & installation", "Unpacking, arrangement, labelling, inventory hand-over", 1, "job", 5000, True),
  ("Teacher training – onboarding", "2-day on-site programme: CT, coding, robotics, safety", 1, "programme", 12000, True),
  ("Refresher training", "One online session per term", 3, "sessions", 2000, True),
  ("On-site support visits", "One per term: lab check, maintenance, teacher support", 3, "visits", 3000, True),
  ("Helpdesk", "Phone / WhatsApp / email on school days", 1, "year", 0, True),
  ("Annual tech exhibition support", "Project planning kit and on-day support", 1, "event", 3000, True),
 ]),

 (2, "AI-Ready Computing", "ai", [
  ("AI-ready laptops", "Core i5 / Ryzen 5, 16 GB RAM, 512 GB SSD, webcam", 3, "nos.", 55000, True),
  ("AI & data software set-up", "Python, Jupyter, spreadsheet, AI and robot-programming tools installed", 1, "set-up", 0, True),
 ]),
 (2, "Artificial Intelligence & IoT Kits", "ai", [
  ("ESP32 development board", "Wi-Fi + Bluetooth, for IoT projects", 4, "nos.", 400, True),
  ("ESP32-CAM module", "Camera board for image projects", 2, "nos.", 600, True),
  ("AI vision camera", "On-board face, object, colour and line recognition; works with Arduino", 2, "nos.", 5500, True),
  ("Voice recognition module", "Offline voice-command module", 2, "nos.", 900, True),
  ("Robotic arm kit", "4-DOF, servo-driven, with mounting hardware", 2, "kits", 4500, True),
 ]),
 (2, "Data Science Kits", "ds", [
  ("Weather-station data kit", "Temperature, humidity, pressure, rain, light and air-quality sensors with data logging", 2, "kits", 3000, True),
  ("Micro SD cards", "16 GB, for data logging", 4, "nos.", 300, True),
  ("Data activity kit", "Survey, sorting and charting cards; ready datasets on the LMS", 1, "set", 1500, True),
 ]),
 (2, "Books, LMS & Training for Classes 9–10", "res", [
  ("Student book – Class 9", "Artificial Intelligence & Data Science", 40, "copies", 90, True),
  ("Student book – Class 10", "Artificial Intelligence & Data Science, with project guide", 40, "copies", 90, True),
  ("Teacher's editions – Classes 9 & 10", "With answers, rubrics and practical-file guidance", 2, "copies", 250, True),
  ("LMS – AI & Data Science labs", "Python notebooks, datasets, AI tools and simulations", 1, "upgrade", 10000, True),
  ("AI & Data Science teacher training", "Additional on-site day", 1, "day", 8000, True),
  ("Class 10 project guidance", "Support for the AI / Data Science practical file and project", 1, "year", 5000, True),
  ("Content development 9–10 (amortised)", "Internal only", 1, "lot", 20000, False),
 ]),

 (3, "Scale-Up: Two Batches at Once", "elec", [
  ("Additional electronics group sets", "4 more complete sets, matching the Foundation sets (8 in total)", 4, "sets", 9500, True),
  ("Additional robot car kits", "With line-follower and Bluetooth modules (8 in total)", 4, "kits", 1700, True),
  ("Additional AI-ready laptops", "Core i5 / Ryzen 5, 16 GB RAM, 512 GB SSD (6 in total)", 3, "nos.", 55000, True),
 ]),
 (3, "Advanced Making & Robotics", "ai", [
   ("3D printer", "FDM, 220 × 220 mm bed, auto-levelling", 1, "no.", 28000, True),
  ("PLA filament", "1 kg rolls, assorted colours", 4, "rolls", 800, True),
  ("Programmable nano drone", "Under 250 g, block & Python coding, with guards", 2, "nos.", 9000, True),
  ("Competition robotics kit", "Metal construction kit with controller, for inter-school events", 2, "kits", 15000, True),
  ("Smart city / smart farm IoT model", "Table-top model with sensors and actuators", 1, "kit", 12000, True),
 ]),
 (3, "Lab Interiors", "safe", [
  ("Modular robotics workstations", "Laminated tops, cable trays, power points", 4, "nos.", 14000, True),
  ("Storage cabinets", "Lockable, for kits and laptops", 2, "nos.", 11000, True),
  ("Themed wall graphics", "Robotics, AI & data science themed walls and signage", 1, "set", 25000, True),
  ("Electrical upgrade", "Surge-protected sockets at every workstation", 1, "lot", 8000, True),
 ]),
 (3, "Premium Programmes", "res", [
  ("Robotics club set-up", "Club structure, weekly activity plan, student leaders", 1, "year", 8000, True),
  ("Competition coaching", "Preparation for one inter-school robotics competition", 1, "event", 7000, True),
  ("Additional on-site visits", "One extra visit per term (6 in total)", 3, "visits", 3000, True),
 ]),
]

CSL_ADDON_COST = 46000  # Agriculture + Banking kits, unit content, training (internal)

ANNUAL_COST = {1: 58000, 2: 85000, 3: 125000}   # internal estimate of Year 2+ delivery cost
