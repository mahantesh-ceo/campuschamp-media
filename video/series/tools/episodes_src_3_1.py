# CANONICAL SOURCE for the Line by Line chapter 3.1 script.
# Edit here, never in 3-1/*.md or 3-1/episodes.json: build.py 3-1 regenerates both.
# Beat fields are the same as episodes_src.py (chapter 1.1). Film map: ../3-1/beats.md.
# Video budget (founder, 2026-12-15): one concept film for the lesson, on bite c4.

ORDER = ['c4']
SINGLE_QUANTITIES = set()


def check_lesson(lesson, run):
    """The film's stated check must be the check its bite carries in content/bp101t/3-1/en.json,
    and the film must never show the programs of that lesson's checks or practice tasks."""
    problems = []
    bites = {b['id']: b for b in lesson.get('bites', [])}
    for ep in EPISODES:
        q = (bites.get(ep['bite'], {}).get('check') or {}).get('q')
        if q and q not in ep['check']:
            problems.append(f"{ep['bite']}: episode check does not quote the bite's question {q!r}")
        for b in ep['beats']:
            for spoiler in ('bp', 'pulse', 'temps', 'Aspirin', 'Amoxicillin', 'stock', '88', '128'):
                if spoiler in b.get('code', '') or spoiler in ''.join(b.get('out', [])):
                    problems.append(f"{ep['bite']}: code uses {spoiler}, which the student must work out")
    return problems


EPISODES = []

L = 'sold = [30, 45, 20, 60, 35]'
def P(x): return L + '\n\nprint(' + x + ')'

EPISODES.append(dict(
    bite='c4', title='Lists: index and slice',
    idea='A list keeps many values in order. An index marks the left edge of each box, so a slice is two cuts: start is in, stop is out.',
    check='MCQ: "What does this print?"',
    covers='explanation: a list (c1), an index from 0 (c2), a slice start:stop, stop not included, open ends (c4); animation cuts; exam note.',
    setting='The strips Raj sold on five days at Campus Pharmacy stand in a row of boxes. Narrator only.',
    beats=[
        dict(part='Many numbers', who='host',
             say='Every evening, Raj writes down how many strips he sold. From Monday to Friday, he has five numbers.',
             screen="Indigo sky, small planet. Five boxes in a row, a day over each: 30, 45, 20, 60, 35."),
        dict(part='Many numbers', who='host',
             say='We could make a new variable for every day. But after a year, that would be hundreds of variables. There is a better way.',
             screen="Variables mon, tue, wed... fill the screen and are crossed out."),
        dict(part='A list', who='host',
             say='It is called a list. A list keeps many values, in order, under a single name.',
             screen="New word: LIST. The boxes slide together on a tray named sold."),
        dict(part='A list', who='host',
             say='We write it in square brackets, with a comma between the values.',
             screen="sold = [30, 45, 20, 60, 35] types in; brackets, then commas glow.",
             code=L, hl=1),
        dict(part='Index', who='host',
             say='Every value has a place number. We call it the index. And be careful here. Python starts to count at zero.',
             screen="New word index; 0, 1, 2, 3, 4 appear at the left edge of each box.",
             code=L, hl=1),
        dict(part='Index', who='host',
             say='So to get the first value, we write zero in the brackets. It prints thirty.',
             screen="print(sold[0]); the first box lights up; output 30.",
             code=P('sold[0]'), hl=3, out=['30']),
        dict(part='Index', who='host',
             say='What about index two? Make a guess.',
             screen="print(sold[2]). A held pause.",
             code=P('sold[2]'), hl=3),
        dict(part='Index', who='host',
             say='It is twenty, the third box. Because we started at zero.',
             screen="The third box lights up; output 20.",
             code=P('sold[2]'), hl=3, out=['20']),
        dict(part='Slice', who='host',
             say='Now the owner asks for a part of the week. Only Tuesday, Wednesday and Thursday. How do we take a part of a list?',
             screen="The three middle boxes get a frame and a question mark."),
        dict(part='Slice', who='host',
             say='Do you remember how we cut a piece out of a string? A list works the same way. We take a slice. In the brackets, we write where to start, a colon, and where to stop.',
             screen="New word slice; print(sold[1:4]) types in: start, colon, stop.",
             code=P('sold[1:4]'), hl=3),
        dict(part='Slice', who='host',
             say='Think of a pair of scissors. Every index stands at the left edge of its box. We cut at the start, and we cut at the stop.',
             screen="Scissors cut at edge 1, then at edge 4.",
             code=P('sold[1:4]'), hl=3),
        dict(part='Slice', who='host',
             say='What is between the cuts comes out, as a new list.',
             screen="45, 20, 60 come out together; output [45, 20, 60].",
             code=P('sold[1:4]'), hl=3, out=['[45, 20, 60]']),
        dict(part='Slice', who='host',
             say='Look at the box at index four. It is not in the slice. We cut before it. So the start is in, and the stop is out.',
             screen="The box at index 4 has a cross; start: in, stop: out.",
             code=P('sold[1:4]'), hl=3),
        dict(part='Slice', who='host',
             say='And here is a quick check. Stop minus start tells you how many values you get.',
             screen="4 - 1 = 3 values.",
             code=P('sold[1:4]'), hl=3),
        dict(part='Slice', who='host',
             say='Is our list broken now? No. Print the list, and all the values are still there. A slice is only a copy.',
             screen="print(sold): all five values.",
             code=P('sold'), hl=3, out=['[30, 45, 20, 60, 35]']),
        dict(part='Open ends', who='host',
             say='You can also leave out a number. With no start, Python begins at the first value.',
             screen="print(sold[:2]); output [30, 45].",
             code=P('sold[:2]'), hl=3, out=['[30, 45]']),
        dict(part='Open ends', who='host',
             say='With no stop, it goes on to the end.',
             screen="print(sold[3:]); output [60, 35].",
             code=P('sold[3:]'), hl=3, out=['[60, 35]']),
        dict(part='Exam note', who='host',
             say='For the exam, remember this. The first index is zero. The start is in the slice. The stop is not. And the list itself does not change.',
             screen="EXAM NOTE sticky: first index, start, stop, the list."),
        dict(part='Your turn', who='host',
             say='Your turn. You will see a list and a slice. Write the index under every value. Draw the cuts. Which values are between them?',
             screen="A row of boxes with question marks and scissors. No answer shown. Fade out.",
             hold=4, pause=2.0),
    ]))
