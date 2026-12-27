# CANONICAL SOURCE for the Line by Line chapter 2.3 script.
# Edit here, never in 2-3/*.md or 2-3/episodes.json: build.py 2-3 regenerates both.
# Beat fields are the same as episodes_src.py (chapter 1.1). Film map: ../2-3/beats.md.
# Video budget (founder, 2026-12-15): one concept film for the lesson, on bite c4.

ORDER = ['c4']
SINGLE_QUANTITIES = {('four', 'four'), ('forty', 'five')}


def check_lesson(lesson, run):
    """The film's stated check must be the check its bite carries in content/bp101t/2-3/en.json,
    and the film must never show the programs of that lesson's checks or practice tasks."""
    problems = []
    bites = {b['id']: b for b in lesson.get('bites', [])}
    for ep in EPISODES:
        q = (bites.get(ep['bite'], {}).get('check') or {}).get('q')
        if q and q not in ep['check']:
            problems.append(f"{ep['bite']}: episode check does not quote the bite's question {q!r}")
        for b in ep['beats']:
            for spoiler in ('doses', 'range', 'day', 'fevers', 'temps'):
                if spoiler in b.get('code', '') or spoiler in ''.join(b.get('out', [])):
                    problems.append(f"{ep['bite']}: code uses {spoiler}, which the student must work out")
    return problems


EPISODES = []

P = 'boxes = [12, 8, 20, 5]\ntotal = 0\nfor n in boxes:\n    total += n\nprint(total)'
IN = 'boxes = [12, 8, 20, 5]\ntotal = 0\nfor n in boxes:\n    total += n\n    print(total)'

EPISODES.append(dict(
    bite='c4', title='The for loop: adding up, one round at a time',
    idea='A for loop runs its block once for each value. Start the total at 0 before the loop, add to it inside the loop, and use it after the loop.',
    check='MCQ: "What does this print?"',
    covers='explanation: for loop, loop variable, iteration (c1), a list of values (c3), accumulator (c4); animation loop; exam note.',
    setting='A delivery at Campus Pharmacy: four boxes on a belt pass one by one; a trace table fills round by round. Narrator only.',
    beats=[
        dict(part='The problem', who='host',
             say='A delivery reaches Campus Pharmacy. There are four boxes of syrup. The number on each box tells how many bottles are inside.',
             screen="Indigo sky, small planet. Four boxes roll in on a belt: 12, 8, 20, 5."),
        dict(part='The problem', who='host',
             say='Raj wants a single number. How many bottles came in all? Here it is easy. But on a busy day, there can be a hundred boxes.',
             screen="Raj, Campus Pharmacy pill. A big question mark on a counter; more and more boxes behind."),
        dict(part='Again and again', who='host',
             say='So watch how he works. He takes a box. He adds its number to the counter. Then he takes the next box, and does the same thing again.',
             screen="Box after box passes the counter; an arrow goes round."),
        dict(part='Again and again', who='host',
             say='Doing the same steps again and again is called a loop.',
             screen="New word: LOOP, the same steps, again and again."),
        dict(part='Write it', who='host',
             say='Let us write it. The numbers go into a list, inside square brackets.',
             screen="boxes = [12, 8, 20, 5] types in; the brackets are ringed.",
             code='boxes = [12, 8, 20, 5]', hl=1),
        dict(part='Write it', who='host',
             say='The counter starts at zero. This line comes before the loop, because Raj clears the counter only once.',
             screen="total = 0 types in; the counter shows 0.",
             code='boxes = [12, 8, 20, 5]\ntotal = 0', hl=2),
        dict(part='Write it', who='host',
             say='Now the loop. The line says, for n in boxes. Read it like this. For each number in boxes, do the lines below.',
             screen="for n in boxes: types in; the colon at the end.",
             code='boxes = [12, 8, 20, 5]\ntotal = 0\nfor n in boxes:\n    total += n', hl=3),
        dict(part='Write it', who='host',
             say='In every round, n holds the next number. And the line inside adds it to the total. After the loop, we print the total.',
             screen="total += n and print(total) type in; n is shown as a small box that will hold each number.",
             code=P, hl=4),
        dict(part='Round by round', who='host',
             say='Let us run it slowly. In the first round, n is twelve. The total goes from zero to that number.',
             screen="The box 12 moves under the counter; the table shows round 1, n 12, total 12.",
             code=P, hl=4),
        dict(part='Round by round', who='host',
             say='Then Python goes back to the top of the loop. Now n is eight. The total becomes twenty.',
             screen="The bar jumps back to the for line. Round 2, n 8, total 20.",
             code=P, hl=4),
        dict(part='Round by round', who='host',
             say='Back to the top again. The next box has twenty bottles. Make a guess. What is the total now?',
             screen="Round 3, n 20, total ?. A held pause.",
             code=P, hl=3),
        dict(part='Round by round', who='host',
             say='It is forty. Then the last box adds five more. The total becomes forty-five.',
             screen="Round 3 total 40; round 4, n 5, total 45.",
             code=P, hl=4),
        dict(part='After the loop', who='host',
             say='There are no more boxes, so the loop ends. Python moves on to the last line, and prints the total.',
             screen="The bar leaves the loop; output 45.",
             code=P, hl=5, out=['45']),
        dict(part='After the loop', who='host',
             say='Each round of a loop is also called an iteration. This list had four numbers. So the loop made four iterations.',
             screen="The four rows of the table light up. New word: ITERATION."),
        dict(part='Inside or outside?', who='host',
             say='Now look at the last line. It starts at the left edge. So it runs only once, after the loop. What if we push it four spaces in?',
             screen="print(total) slides under total += n.",
             code=IN, hl=5),
        dict(part='Inside or outside?', who='host',
             say='Now it is inside the loop. So it runs in every round. You see the total growing, line by line.',
             screen="Output: 12, 20, 40, 45, one line for each round.",
             code=IN, hl=5, out=['12', '20', '40', '45']),
        dict(part='Why loops matter', who='host',
             say='And on that busy day with a hundred boxes? Raj changes only the list. The loop stays the same.',
             screen="The list grows longer; the two loop lines do not change."),
        dict(part='Exam note', who='host',
             say='For the exam, remember this. A for loop runs its block for each value. Start the total at zero, before the loop. Add to it inside the loop. After the loop, print it.',
             screen="EXAM NOTE sticky: Before, total = 0; Inside, total += n; After, print(total)."),
        dict(part='Your turn', who='host',
             say='Your turn. You will see a loop that adds numbers. Draw a small table. Write n, and the total, for every round. What is the total at the end?',
             screen="An empty table: round, n, total. No answer shown. Fade out.",
             hold=4, pause=2.0),
    ]))
