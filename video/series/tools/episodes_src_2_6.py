# CANONICAL SOURCE for the Line by Line chapter 2.6 script.
# Edit here, never in 2-6/*.md or 2-6/episodes.json: build.py 2-6 regenerates both.
# Beat fields are the same as episodes_src.py (chapter 1.1). Film map: ../2-6/beats.md.
# Video budget (founder, 2026-12-15): one concept film for the lesson, on bite c4.

ORDER = ['c4']
SINGLE_QUANTITIES = {('two', 'hundred'), ('six', 'hundred'), ('four', 'hundred')}


def check_lesson(lesson, run):
    """The film's stated check must be the check its bite carries in content/bp101t/2-6/en.json,
    and the film must never show the programs of that lesson's checks or practice tasks."""
    problems = []
    bites = {b['id']: b for b in lesson.get('bites', [])}
    for ep in EPISODES:
        q = (bites.get(ep['bite'], {}).get('check') or {}).get('q')
        if q and q not in ep['check']:
            problems.append(f"{ep['bite']}: episode check does not quote the bite's question {q!r}")
        for b in ep['beats']:
            for spoiler in ('bmi', 'youngs', 'clarks', 'safe_dose', '-5', '500', 'mg_per_kg', '70'):
                if spoiler in b.get('code', '') or spoiler in ''.join(b.get('out', [])):
                    problems.append(f"{ep['bite']}: code uses {spoiler}, which the student must work out")
    return problems


EPISODES = []

A0 = 'def find_dose(kg):\n    return kg * 10\n\nprint(find_dose({}))'
G = 'def find_dose(kg):\n    if kg <= 0:\n        return 0\n    dose = kg * 10\n    if dose > 400:\n        dose = 400\n    return dose'
A1 = G + '\n\nprint(find_dose({}))'

EPISODES.append(dict(
    bite='c4', title='Safety checks inside a function',
    idea='A correct sum can still be a wrong answer. Check the input first, then calculate, then check the result, all inside the function.',
    check='MCQ: "Someone typed a weight of -5 kg. What does this print?"',
    covers='explanation: a function that refuses impossible input and keeps to a limit (c4); return inside an if ends the function; exam note.',
    setting='A dose calculator for an example medicine at Campus Pharmacy; two guards stand inside it. Narrator only.',
    beats=[
        dict(part='The calculator', who='host',
             say='Campus Pharmacy builds a small dose calculator. Our example medicine needs ten milligrams for every kilogram of the child.',
             screen="Indigo sky, small planet. A child on a scale; a rule card: 10 mg for every kg; a tag: example medicine."),
        dict(part='The calculator', who='host',
             say='The function is short. It takes the weight, and returns the weight times ten.',
             screen="def find_dose(kg): return kg * 10 types in; a road from weight to dose.",
             code=A0.format('20'), hl=2),
        dict(part='The calculator', who='host',
             say='A child weighs twenty kilograms. Run it. It prints two hundred milligrams. That is right.',
             screen="20 travels through; output 200; a tick.",
             code=A0.format('20'), hl=4, out=['200']),
        dict(part='Two bad answers', who='host',
             say='Then somebody is in a hurry, and types a minus sign by mistake. Make a guess. What will it print?',
             screen="find_dose(-20). A held pause.",
             code=A0.format('-20'), hl=4),
        dict(part='Two bad answers', who='host',
             say='Minus two hundred! No dose can be less than zero. But Python gives no error. It only does the sum.',
             screen="Output -200; a cross.",
             code=A0.format('-20'), hl=4, out=['-200']),
        dict(part='Two bad answers', who='host',
             say='Next comes a teenager of sixty kilograms. It prints six hundred. But the leaflet of this medicine says, never more than four hundred.',
             screen="find_dose(60); output 600; the leaflet: never more than 400 mg; a cross.",
             code=A0.format('60'), hl=4, out=['600']),
        dict(part='Two guards', who='host',
             say='The sum is correct. But the answer is not safe. So we put two guards inside the function.',
             screen="Two guards appear on the road, before and after the sum."),
        dict(part='Two guards', who='host',
             say='The first guard stands at the door. It checks what comes in. If the weight is zero or less, it stops there. It returns zero.',
             screen="if kg <= 0: return 0 types in; guard 1 lights up.",
             code=G, hl=2),
        dict(part='Two guards', who='host',
             say='Return also ends the function. So the lines below will not run.',
             screen="The lines below are dimmed.",
             code=G, hl=3),
        dict(part='Two guards', who='host',
             say='Next comes the sum. We give the answer a name, dose.',
             screen="dose = kg * 10 types in.",
             code=G, hl=4),
        dict(part='Two guards', who='host',
             say='The second guard stands at the exit. It checks the answer. If the dose is above the limit, it brings the dose down to the limit. Then we return the dose.',
             screen="if dose > 400: dose = 400 and return dose type in; guard 2 lights up.",
             code=G, hl=5),
        dict(part='Try again', who='host',
             say='Now try the mistake again. The first guard stops it at the door. The answer is zero.',
             screen="-20 is stopped at guard 1; output 0.",
             code=A1.format('-20'), hl=3, out=['0']),
        dict(part='Try again', who='host',
             say='Now the teenager comes back, with sixty kilograms. The first guard lets it pass. The sum gives six hundred. What will come out? Make a guess.',
             screen="60 passes guard 1, becomes 600, and waits at guard 2.",
             code=A1.format('60'), hl=5),
        dict(part='Try again', who='host',
             say='Four hundred. The second guard brought it down to the limit.',
             screen="600 becomes 400; output 400.",
             code=A1.format('60'), hl=6, out=['400']),
        dict(part='Try again', who='host',
             say='And the child of twenty kilograms? Both guards let it pass. The answer is still two hundred.',
             screen="20 passes both guards; output 200.",
             code=A1.format('20'), hl=7, out=['200']),
        dict(part='Why inside?', who='host',
             say='The guards live inside the function. So every program that calls it is safe. Nobody has to remember the checks.',
             screen="A label printer, a phone and a ward list all call the same function."),
        dict(part='Exam note', who='host',
             say='For the exam, remember the order. First check the input. Then calculate. Then check the result. And remember, a return inside an if ends the function early.',
             screen="EXAM NOTE sticky: Input, Result, return in an if."),
        dict(part='Your turn', who='host',
             say='Your turn. You will see a weight going into a function like this. Follow it from guard to guard. Where does it stop, and what comes back?',
             screen="A road with two guards and a question mark. No answer shown. Fade out.",
             hold=4, pause=2.0),
    ]))
