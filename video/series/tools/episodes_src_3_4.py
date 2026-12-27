# CANONICAL SOURCE for the Line by Line chapter 3.4 script.
# Edit here, never in 3-4/*.md or 3-4/episodes.json: build.py 3-4 regenerates both.
# Beat fields are the same as episodes_src.py (chapter 1.1). Film map: ../3-4/beats.md.
# Video budget (founder, 2026-12-15): one concept film for the lesson, on bite c5.

ORDER = ['c5']
SINGLE_QUANTITIES = set()


def check_lesson(lesson, run):
    """The film's stated check must be the check its bite carries in content/bp101t/3-4/en.json,
    and the film must never show the programs of that lesson's checks or practice tasks."""
    problems = []
    bites = {b['id']: b for b in lesson.get('bites', [])}
    for ep in EPISODES:
        q = (bites.get(ep['bite'], {}).get('check') or {}).get('q')
        if q and q not in ep['check']:
            problems.append(f"{ep['bite']}: episode check does not quote the bite's question {q!r}")
        for b in ep['beats']:
            for spoiler in ('pulse', 'sugar', 'mg_per_kg', 'weight', 'temps', '39', '104', '110'):
                if spoiler in b.get('code', '') or spoiler in ''.join(b.get('out', [])):
                    problems.append(f"{ep['bite']}: code uses {spoiler}, which the student must work out")
    return problems


EPISODES = []

B = 'import numpy as np\n\ndays = [5, 9, 4, 11, 6]\nt = np.array(days)'
def P(x): return B + '\n\nprint(' + x + ')'

EPISODES.append(dict(
    bite='c5', title='NumPy: keep only what you need',
    idea='Ask an array one question and every value gets its own answer. That row of True and False is a mask: put it in the brackets, and only the True values stay.',
    check='MCQ: "What does this print?"',
    covers='explanation: import numpy, an array (c1), maths on the whole array (c2), a condition gives True and False, filtering, counting with sum (c5); exam note.',
    setting='The vaccine fridge of Campus Pharmacy, measured on five mornings; it must not be warmer than 8 degrees. Narrator only.',
    beats=[
        dict(part='The fridge', who='host',
             say='Campus Pharmacy keeps its vaccines in a fridge. It must never be warmer than eight degrees. So every morning, Raj writes down the temperature.',
             screen="Indigo sky, small planet. A fridge with a thermometer; five readings appear: 5, 9, 4, 11, 6; the limit: 8 degrees."),
        dict(part='The fridge', who='host',
             say='Which mornings were too warm? With a loop, we would look at the values one after the other. But there is a faster way.',
             screen="A magnifying glass goes from box to box."),
        dict(part='An array', who='host',
             say='It is called NumPy, a toolbox for numbers. NumPy turns a list into an array. An array is a row of numbers that work together.',
             screen="New word: ARRAY; the five boxes slide together into one block."),
        dict(part='An array', who='host',
             say='First, we import NumPy, with the short name np. Then we give our list to np dot array. We call the result t, for temperature.',
             screen="The four lines type in.",
             code=B, hl=4),
        dict(part='One question', who='host',
             say='Now we ask a question. Which values of t are more than eight? We ask it only once. Make a guess. What will Python print?',
             screen="print(t > 8) types in. A held pause.",
             code=P('t > 8'), hl=6),
        dict(part='One question', who='host',
             say='Every value gets its own answer. False, True, False, True, False. We asked a single question, and we did not write a loop.',
             screen="The question falls on all the boxes together; under each box, True or False.",
             code=P('t > 8'), hl=6, out=['[False  True False  True False]']),
        dict(part='The mask', who='host',
             say='This row of answers is called a mask. Think of a card with windows. Where the answer is True, there is an open window. Where it is False, it is closed.',
             screen="New word mask: a card with open and closed windows."),
        dict(part='The mask', who='host',
             say='Now put the mask into square brackets, after the name of the array.',
             screen="print(t[t > 8]) types in.",
             code=P('t[t > 8]'), hl=6),
        dict(part='The mask', who='host',
             say='The mask slides over the values. Only the ones in an open window stay. These are the warm mornings.',
             screen="The card moves over the row; 9 and 11 come out; output [ 9 11].",
             code=P('t[t > 8]'), hl=6, out=['[ 9 11]']),
        dict(part='The mask', who='host',
             say='You can read this line like a sentence. Give me t, where t is more than eight.',
             screen="t[ t > 8 ] with its two parts marked: give me t / where t > 8.",
             code=P('t[t > 8]'), hl=6),
        dict(part='How many?', who='host',
             say='And how many warm mornings were there? For Python, True counts as one. And False counts as zero. So we add up the mask, with sum.',
             screen="0, 1, 0, 1, 0 under the answers; print((t > 8).sum()) types in.",
             code=P('(t > 8).sum()'), hl=6),
        dict(part='How many?', who='host',
             say='It prints two. Time to call the fridge mechanic.',
             screen="Output 2; the fridge gets a warning sign.",
             code=P('(t > 8).sum()'), hl=6, out=['2']),
        dict(part='A common mistake', who='host',
             say='Now be careful. Can we ask the same question to the list, and not the array?',
             screen="print(days > 8) types in. A held pause.",
             code=P('days > 8'), hl=6),
        dict(part='A common mistake', who='host',
             say='No, we get a type error. A list cannot answer for all its values together. Only an array can. So change the list into an array first.',
             screen="TypeError; the list with separate boxes, the array as one block.",
             code=P('days > 8'), hl=6),
        dict(part='Exam note', who='host',
             say='For the exam, remember this. A question on an array gives True and False. In square brackets, it keeps only the True values. And the sum of the mask tells you how many.',
             screen="EXAM NOTE sticky: t > 8, t[t > 8], (t > 8).sum()."),
        dict(part='Your turn', who='host',
             say='Your turn. You will see an array and a question. Write True or False under every value. Which values stay?',
             screen="A row of boxes and a card with windows, all question marks. No answer shown. Fade out.",
             hold=4, pause=2.0),
    ]))
