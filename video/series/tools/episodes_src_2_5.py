# CANONICAL SOURCE for the Line by Line chapter 2.5 script.
# Edit here, never in 2-5/*.md or 2-5/episodes.json: build.py 2-5 regenerates both.
# Beat fields are the same as episodes_src.py (chapter 1.1). Film map: ../2-5/beats.md.
# Video budget (founder, 2026-12-15): one concept film for the lesson, on bite c3.

ORDER = ['c3']
SINGLE_QUANTITIES = set()


def check_lesson(lesson, run):
    """The film's stated check must be the check its bite carries in content/bp101t/2-5/en.json,
    and the film must never show the programs of that lesson's checks or practice tasks."""
    problems = []
    bites = {b['id']: b for b in lesson.get('bites', [])}
    for ep in EPISODES:
        q = (bites.get(ep['bite'], {}).get('check') or {}).get('q')
        if q and q not in ep['check']:
            problems.append(f"{ep['bite']}: episode check does not quote the bite's question {q!r}")
        for b in ep['beats']:
            for spoiler in ('double', 'dose', 'volume', 'ml', 'total_tablets', 'Shake', 'weight'):
                if spoiler in b.get('code', '') or spoiler in ''.join(b.get('out', [])):
                    problems.append(f"{ep['bite']}: code uses {spoiler}, which the student must work out")
    return problems


EPISODES = []

F = 'def price(strips):\n    return strips * 20'
P = F + '\n\ncost = price(3)\nprint(cost)'
P2 = F + '\n\ncost = price(3)\nprint(cost + 10)'
BAD = 'def price(strips):\n    print(strips * 20)\n\ncost = price(3)\nprint(cost)'

EPISODES.append(dict(
    bite='c3', title='Functions: return or print?',
    idea='A function is a small machine: something goes in, an answer comes back. return hands the answer to the program; print only shows it on the screen.',
    check='MCQ: "What does this print?"',
    covers='explanation: def, a call (c1), a parameter (c2), return and None (c3); animation call; exam note.',
    setting='Raj works out the price of tablet strips all day, so the film builds a machine for it. Narrator only.',
    beats=[
        dict(part='The problem', who='host',
             say='At Campus Pharmacy, each strip of tablets costs twenty rupees. All day long, Raj does the same sum. The number of strips, times the price.',
             screen="Indigo sky, small planet. Strips on a counter; the same sum again and again."),
        dict(part='The problem', who='host',
             say='So let us build a small machine for it. He puts in the number of strips. The machine does the sum, and gives the answer back.',
             screen="A machine with a funnel on top and a way out on the side."),
        dict(part='A machine with a name', who='host',
             say='In Python, a machine like this is called a function. It has a name, and it does a single job.',
             screen="New word: FUNCTION, a block of code with a name."),
        dict(part='Build it', who='host',
             say='The word def tells Python, I am building a function. Its name is price. In the brackets, we write what it needs. The number of strips.',
             screen="def price(strips): types in; the machine gets its name plate and its funnel label.",
             code=F, hl=1),
        dict(part='Build it', who='host',
             say='Inside, it does the sum. And the word return gives the answer back.',
             screen="return strips * 20 types in; the way out lights up.",
             code=F, hl=2),
        dict(part='Build it', who='host',
             say='Run it now, and nothing happens. We built the machine, but nobody used it.',
             screen="Run; the output stays empty; the machine sleeps.",
             code=F, hl=2),
        dict(part='Use it', who='host',
             say='To use a function, we call it. We write its name, and put three in the brackets.',
             screen="cost = price(3) types in.",
             code=P, hl=4),
        dict(part='Use it', who='host',
             say='Now watch. Three goes in. The machine works out sixty. And return sends it back, to the place where we called.',
             screen="3 drops into the funnel; the gears turn; 60 comes out and lands in the box cost.",
             code=P, hl=2),
        dict(part='Use it', who='host',
             say='So the answer is in cost. We can print it.',
             screen="Output 60.",
             code=P, hl=5, out=['60']),
        dict(part='Use it', who='host',
             say='And we can use it again. This customer wants home delivery, for ten rupees more. We add it to cost. The screen shows seventy.',
             screen="print(cost + 10); output 70.",
             code=P2, hl=5, out=['70']),
        dict(part='One word changes', who='host',
             say='Now look closely. We change only this word. Not return, but print.',
             screen="return turns into print on line 2.",
             code=BAD, hl=2),
        dict(part='One word changes', who='host',
             say='We run it with three strips again. Make a guess. What will the screen show?',
             screen="The machine now has a screen, and its way out is closed. A held pause.",
             code=BAD, hl=4),
        dict(part='One word changes', who='host',
             say='First, it shows sixty. That looks right. But then it shows None!',
             screen="Output: 60, then None.",
             code=BAD, hl=5, out=['60', 'None']),
        dict(part='What went wrong', who='host',
             say='This machine has a screen, but no way out. It showed the number to us. But it gave nothing back to the program.',
             screen="60 on the machine's screen; the way out is closed; the box cost waits."),
        dict(part='What went wrong', who='host',
             say='So cost holds None. That is the Python word for nothing. And you cannot add a delivery charge to nothing.',
             screen="None in the box; cost + 10 is crossed out."),
        dict(part='Return or print?', who='host',
             say='So remember the difference. Print shows a value to you. Return gives a value to the program.',
             screen="Two cards: print, for your eyes; return, for the program."),
        dict(part='Exam note', who='host',
             say='For the exam, remember this. The word def builds a function. Its name with brackets calls it. Return sends the answer back. Without return, you get None.',
             screen="EXAM NOTE sticky: def, call, return, no return."),
        dict(part='Your turn', who='host',
             say='Your turn. You will see a short function, and a call. Follow the number. What goes in? What comes back? And what does the last line print?',
             screen="A machine with a question mark at each end. No answer shown. Fade out.",
             hold=4, pause=2.0),
    ]))
