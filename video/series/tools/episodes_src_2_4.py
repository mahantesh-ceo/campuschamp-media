# CANONICAL SOURCE for the Line by Line chapter 2.4 script.
# Edit here, never in 2-4/*.md or 2-4/episodes.json: build.py 2-4 regenerates both.
# Beat fields are the same as episodes_src.py (chapter 1.1). Film map: ../2-4/beats.md.
# Video budget (founder, 2026-12-15): one concept film for the lesson, on bite c3.

ORDER = ['c3']
SINGLE_QUANTITIES = set()


def check_lesson(lesson, run):
    """The film's stated check must be the check its bite carries in content/bp101t/2-4/en.json,
    and the film must never show the programs of that lesson's checks or practice tasks."""
    problems = []
    bites = {b['id']: b for b in lesson.get('bites', [])}
    for ep in EPISODES:
        q = (bites.get(ep['bite'], {}).get('check') or {}).get('q')
        if q and q not in ep['check']:
            problems.append(f"{ep['bite']}: episode check does not quote the bite's question {q!r}")
        for b in ep['beats']:
            for spoiler in ('stock', 'amount', 'hours', 'Dispense', 'Strips', 'dose', 'year', 'temp', 'readings'):
                if spoiler in b.get('code', '') or spoiler in ''.join(b.get('out', [])):
                    problems.append(f"{ep['bite']}: code uses {spoiler}, which the student must work out")
    return problems


EPISODES = []

P = 'syrup = 450\nbottles = 0\nwhile syrup >= 100:\n    syrup -= 100\n    bottles += 1\nprint(bottles)'
BAD = 'syrup = 450\nbottles = 0\nwhile syrup >= 100:\n    bottles += 1\nprint(bottles)'

EPISODES.append(dict(
    bite='c3', title='The while loop, and how it stops',
    idea='A while loop asks its question before every round. Something inside the block must change the answer, or the loop never ends.',
    check='MCQ: "What happens if nothing in a while loop ever changes its condition?"',
    covers='explanation: while loop (c1), a loop with an end and an infinite loop (c3), how to stop it; animation loop; exam note.',
    setting='Raj fills small bottles from a can of cough syrup, as long as there is enough for a full bottle. Narrator only.',
    beats=[
        dict(part='The problem', who='host',
             say='Campus Pharmacy buys cough syrup in a big can. Raj fills it into small bottles. Each bottle holds a hundred millilitres.',
             screen="Indigo sky, small planet. A big can with a tap; the first bottle fills."),
        dict(part='The problem', who='host',
             say='How many bottles will he fill? He does not know. So he follows a simple rule. While there is enough syrup for a full bottle, he fills the next bottle.',
             screen="Raj, Campus Pharmacy pill. The rule on a card."),
        dict(part='Ask, then repeat', who='host',
             say='Python has a loop for this kind of work. It is called a while loop.',
             screen="New word: WHILE LOOP, repeats while the answer is True."),
        dict(part='Ask, then repeat', who='host',
             say='It asks a question first. If the answer is True, it runs the block. Then it goes back, and asks the same question again. When the answer is False, it stops.',
             screen="A flow: question, True, block, back to the question; False, stop."),
        dict(part='Write it', who='host',
             say='Let us write it. First, the syrup in the can. Then a counter for the bottles. It starts at zero.',
             screen="syrup = 450 and bottles = 0 type in; the can shows 450 ml.",
             code='syrup = 450\nbottles = 0', hl=1),
        dict(part='Write it', who='host',
             say='Now the loop. While syrup is a hundred or more. Python will ask this question before every round.',
             screen="while syrup >= 100: types in; a question card appears.",
             code='syrup = 450\nbottles = 0\nwhile syrup >= 100:\n    syrup -= 100', hl=3),
        dict(part='Write it', who='host',
             say='Inside the loop, we take a hundred millilitres out of the can. And we count the bottle. After the loop, we print the counter.',
             screen="syrup -= 100, bottles += 1 and print(bottles) type in.",
             code=P, hl=4),
        dict(part='Round by round', who='host',
             say='Run it. Is there enough syrup? Yes. So Python runs the block. The can goes down, and the counter goes up.',
             screen="450 is enough: True. The can drops to 350; bottle 1 stands on the shelf.",
             code=P, hl=3),
        dict(part='Round by round', who='host',
             say='Then Python goes back, and asks again. Yes, there is still enough. It fills the next bottle, and the next, and the next.',
             screen="350, 250, 150, 50; four bottles.",
             code=P, hl=4),
        dict(part='Round by round', who='host',
             say='Now look at the can. Only fifty millilitres are left. Make a guess. Will the loop run again?',
             screen="The can shows 50 ml; the question card shows a question mark. A held pause.",
             code=P, hl=3),
        dict(part='It stops', who='host',
             say='No. That is not enough for a full bottle. The answer is False now, so the loop stops. Python goes to the last line, and prints four.',
             screen="False; the bar leaves the loop; output 4.",
             code=P, hl=6, out=['4']),
        dict(part='The loop that never stops', who='host',
             say='Now see the most common mistake with a while loop. We forget this line. It is the line that takes syrup out of the can.',
             screen="syrup -= 100 is ringed, then it fades out and leaves a gap.",
             code=BAD, hl=3),
        dict(part='The loop that never stops', who='host',
             say='Python runs the block. But the can stays full. So the answer is always True. The loop goes round and round, and never stops.',
             screen="The can stays at 450; the bar races; the counter runs wild.",
             code=BAD, hl=4),
        dict(part='The loop that never stops', who='host',
             say='This is called an infinite loop. You get no error message. You get no output. The program just looks stuck.',
             screen="New word: INFINITE LOOP. The output box stays empty.",
             code=BAD, hl=4),
        dict(part='How to stop it', who='host',
             say='Do not worry. Press the Stop button. Or hold the Control key, and press C. Your computer is safe.',
             screen="A red Stop button; the keys Ctrl and C."),
        dict(part='How to stop it', who='host',
             say='Then ask yourself this question. Which line in my loop changes the condition? Here, it is the line that takes syrup out.',
             screen="while syrup >= 100: and syrup -= 100, the word syrup lights up in both."),
        dict(part='Exam note', who='host',
             say='For the exam, remember this. A while loop repeats while its condition is True. Something inside the loop must change the condition. If nothing changes it, the loop is infinite.',
             screen="EXAM NOTE sticky: while loop, Inside the loop, Infinite loop."),
        dict(part='Your turn', who='host',
             say='Your turn. Next time you see a while loop, find its condition. Then find the line that changes it. What will happen if that line is missing?',
             screen="A loop with an empty gap inside. No answer shown. Fade out.",
             hold=4, pause=2.0),
    ]))
