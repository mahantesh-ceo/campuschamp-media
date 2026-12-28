# CANONICAL SOURCE for the Line by Line chapter 5.1 script.
# Edit here, never in 5-1/*.md or 5-1/episodes.json: build.py 5-1 regenerates both.
# Beat fields are the same as episodes_src.py (chapter 1.1). Film map: ../5-1/beats.md.
# Video budget (founder, 2026-12-15): one concept film for the lesson, on bite c1.

ORDER = ['c1']
SINGLE_QUANTITIES = set()


def check_lesson(lesson, run):
    """The film's stated check must be the check its bite carries in content/bp101t/5-1/en.json,
    and the film must never show the programs of that lesson's checks or practice tasks."""
    problems = []
    bites = {b['id']: b for b in lesson.get('bites', [])}
    for ep in EPISODES:
        q = (bites.get(ep['bite'], {}).get('check') or {}).get('q')
        if q and q not in ep['check']:
            problems.append(f"{ep['bite']}: episode check does not quote the bite's question {q!r}")
        for b in ep['beats']:
            for spoiler in ('moisture', '8.5', '4.3', 'stability'):
                if spoiler in b.get('code', '') or spoiler in ''.join(b.get('out', [])):
                    problems.append(f"{ep['bite']}: code uses {spoiler}, which the student must work out")
    return problems


EPISODES = []

R = 'import matplotlib.pyplot as plt\n\nhours = [0, 4, 8, 12, 16]\ntemp = [103, 102, 100, 101, 99]\n'

EPISODES.append(dict(
    bite='c1', title='Your first line plot: from two lists to a picture',
    idea='plt.plot(x, y) takes two lists of the same length. It makes a point from each pair and joins the points in the order of the lists. A line shows a change that is hard to see in a row of numbers.',
    check='MCQ: "Which points does this line join?"',
    covers='explanation: import matplotlib.pyplot as plt, plt.plot(x, y), x and y, pairs become points, plt.show(), the y axis does not start at zero (c1), a marker for the real measurements; exam note.',
    setting='A child has a fever; the nurse measures the temperature every four hours. Narrator only.',
    beats=[
        dict(part='A fever', who='host',
             say='A child has a fever. Every four hours, a nurse measures the temperature. After a day, she has some numbers on a sheet.',
             screen="Indigo sky, small planet. A child in bed; five readings appear with their times."),
        dict(part='A fever', who='host',
             say='Is the child getting better? You have to read number after number, and think. A picture would show it in a second.',
             screen="A magnifying look over the numbers; then a dashed empty chart with a question mark."),
        dict(part='The tool', who='host',
             say='Python has a library for pictures of data. Its name is matplotlib. We import the part that we need, and give it the short name p l t.',
             screen="import matplotlib.pyplot as plt types in; NEW WORD: matplotlib.",
             code='import matplotlib.pyplot as plt', hl=1),
        dict(part='Two lists', who='host',
             say='Now we write a pair of lists. The hours. And the temperature at each hour. Both lists must have the same length.',
             screen="hours and temp type in; the values stand in pairs.",
             code=R, hl=3),
        dict(part='plot', who='host',
             say='The command is called plot. The first list goes along the bottom. We call it x. The next list goes up the side. We call it y.',
             screen="plt.plot(hours, temp); the x axis and the y axis appear.",
             code=R + 'plt.plot(hours, temp)', hl=5),
        dict(part='plot', who='host',
             say='Python takes the first value from each list. That makes a pair, and the pair is a point. Then the next pair, and the next.',
             screen="Pair by pair, guide lines meet in a point.",
             code=R + 'plt.plot(hours, temp)', hl=5),
        dict(part='plot', who='host',
             say='Then it joins the points with straight lines, in the order of the lists. And with show, the picture is finished, and comes to the screen.',
             screen="The line is drawn from point to point; plt.show() types in.",
             code=R + 'plt.plot(hours, temp)\nplt.show()', hl=6),
        dict(part='Read it', who='host',
             say='Now look at the line. At some point, the fever came back a little. At which hour? Make a guess.',
             screen="The finished chart. A held pause.",
             code=R + 'plt.plot(hours, temp)\nplt.show()', hl=6),
        dict(part='Read it', who='host',
             say='The answer is, hour twelve. The line goes down, then up, then down again. Your eye finds it at once. In the row of numbers, you could easily miss it.',
             screen="The point at hour 12 glows; the 101 in the list glows."),
        dict(part='The real points', who='host',
             say='A small extra makes this chart more honest. With marker, every real measurement gets a circle. Between the circles, nobody measured. There, the line is only a help for the eye.',
             screen="marker=\"o\"; circles on the five points; the pieces between turn pale.",
             code=R + 'plt.plot(hours, temp,\n         marker="o")\nplt.show()', hl=6),
        dict(part='Read the axis', who='host',
             say='And always read the numbers on the axis. This axis does not start at zero. Matplotlib zooms in on the data, so a small change can look big.',
             screen="The y axis glows: 99 to 103; beside it, the same data from zero is almost flat."),
        dict(part='The order', who='host',
             say='What if you swap the lists? You get no error message. But the hours now go up the side, and the picture makes no sense. So, x first, then y.',
             screen="plt.plot(temp, hours): a strange zigzag.",
             code=R + 'plt.plot(temp, hours)\nplt.show()', hl=5),
        dict(part='Exam note', who='host',
             say='For the exam, remember this. Import the library as p l t. Plot takes x first, and then y. And show brings the picture to the screen.',
             screen="EXAM NOTE sticky: import, plt.plot(x, y), plt.show()."),
        dict(part='Your turn', who='host',
             say='Your turn. You will see a small program with a pair of lists. Take the first value from each. That is the first point. Then go on. Which points does the line join?',
             screen="Two lists with question marks; dashed lines join them in pairs. No answer shown. Fade out.",
             hold=4, pause=2.0),
    ]))
