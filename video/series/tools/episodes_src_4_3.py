# CANONICAL SOURCE for the Line by Line chapter 4.3 script.
# Edit here, never in 4-3/*.md or 4-3/episodes.json: build.py 4-3 regenerates both.
# Beat fields are the same as episodes_src.py (chapter 1.1). Film map: ../4-3/beats.md.
# Video budget (founder, 2026-12-15): one concept film for the lesson, on bite c4.

ORDER = ['c4']
SINGLE_QUANTITIES = set()


def check_lesson(lesson, run):
    """The film's stated check must be the check its bite carries in content/bp101t/4-3/en.json,
    and the film must never show the programs of that lesson's checks or practice tasks."""
    problems = []
    bites = {b['id']: b for b in lesson.get('bites', [])}
    for ep in EPISODES:
        q = (bites.get(ep['bite'], {}).get('check') or {}).get('q')
        if q and q not in ep['check']:
            problems.append(f"{ep['bite']}: episode check does not quote the bite's question {q!r}")
        for b in ep['beats']:
            for spoiler in ('B101', 'dissolution'):
                if spoiler in b.get('code', '') or spoiler in ''.join(b.get('out', [])):
                    problems.append(f"{ep['bite']}: code uses {spoiler}, which the student must work out")
    return problems


EPISODES = []

R = 'import pandas as pd\n\ndf = pd.read_csv("visits.csv")'
O = ['       wait', 'count   5.0', 'mean   24.0', 'std    37.0', 'min     5.0', '25%     5.0', '50%    10.0', '75%    10.0', 'max    90.0']

EPISODES.append(dict(
    bite='c4', title='describe(): what the average hides',
    idea='describe() gives a summary of every number column. The count shows missing values, the mean is the average, min and max show the extremes, and 50% is the median. An average alone can hide the most important value.',
    check='MCQ: "`describe()` shows an assay mean of 99.7 and a min of 94.1. The limit is 95 to 105. What do you conclude?"',
    covers='explanation: describe(), count, mean, std, min, quartiles, median, max (c4); a count below the number of rows means a missing value (c3); looks back to 2.1 style limits and ahead to 5.3; exam note.',
    setting='The health centre of a college on a busy morning: how long did the patients wait? Narrator only.',
    files={'visits.csv': 'name,wait\nAsha,5\nRavi,10\nMeera,5\nImran,90\nDivya,10\nJohn,\n'},
    beats=[
        dict(part='A busy morning', who='host',
             say='This is a health centre at a college. Six patients came this morning. For every patient, the nurse writes down how long they waited, in minutes.',
             screen="Indigo sky, small planet. Six patients on chairs, a clock; waiting times appear on small cards; the last card is empty."),
        dict(part='A busy morning', who='host',
             say='The doctor has a simple question. Do our patients wait too long?',
             screen="A speech bubble: Do our patients wait too long?"),
        dict(part='Too much to read', who='host',
             say='We read the file with pandas. With six rows, we could just look at them. But think of a whole year. Nobody reads thousands of rows.',
             screen="read_csv types in; six bars, then a very long list scrolls by.",
             code=R, hl=3),
        dict(part='describe', who='host',
             say='So we ask pandas for a summary. The word is describe. It looks at every column of numbers, and tells us the most important facts.',
             screen="print(df.describe().round(1)) types in.",
             code=R + '\nprint(df.describe().round(1))', hl=4),
        dict(part='describe', who='host',
             say='We run it. That is a lot of numbers. Do not worry. We read them slowly, from the top.',
             screen="Run: the summary, eight lines.",
             code=R + '\nprint(df.describe().round(1))', hl=4, out=O),
        dict(part='count', who='host',
             say='The first line is the count. Pandas counted five values. But six patients came. So a value is missing. The nurse forgot to write it down.',
             screen="count lights up; John's bar is an empty dashed box."),
        dict(part='mean', who='host',
             say='The second line is the mean. That is the average. Twenty four minutes. That sounds fine. But now a question for you. Did most patients wait about that long?'.replace('Twenty four minutes. That sounds fine.', 'It sounds fine.'),
             screen="mean lights up; a line at 24 across the bars; question. A held pause."),
        dict(part='min and max', who='host',
             say='Look at the smallest value, and at the largest value. Min, and max. The longest wait was ninety minutes.',
             screen="min and max light up; the shortest and the longest bar glow."),
        dict(part='min and max', who='host',
             say='A single patient waited an hour and a half. He pulls the average up. And nobody else waited anything like the average.',
             screen="Imran's bar pulls the line to the right; the other bars are far from it."),
        dict(part='the middle', who='host',
             say='So pandas gives us another number. Look at the line with fifty percent. Put all the values in order, and take the one in the middle. It is called the median. Here it is ten minutes.'.replace('take the one in the middle', 'take the middle value'),
             screen="The bars sort by length; the middle bar glows: 10."),
        dict(part='the middle', who='host',
             say='A single long wait cannot pull the median. Imagine he waited a whole day. The mean would jump. The median would not move.',
             screen="Imran's bar grows and grows; the mean line runs away, the median line stays."),
        dict(part='The answer', who='host',
             say='Now we have a real answer for the doctor. Most patients wait only a short time. But somebody waited far too long, and we should find out why.',
             screen="Doctor card: most: about 10 minutes; one: 90 minutes, why?"),
        dict(part='The rest', who='host',
             say='What about the other lines? The standard deviation tells us how far the values are spread. And the lines with twenty five and seventy five percent cut the ordered values into quarters.'.replace('with twenty five and seventy five percent', 'above and below the median'),
             screen="std, 25%, 75% light up in turn."),
        dict(part='Exam note', who='host',
             say='For the exam, remember this. The count shows if values are missing. The mean is the average, and fifty percent is the median. Min and max show the extremes. Never trust the mean alone.',
             screen="EXAM NOTE sticky: count, mean and 50%, min and max."),
        dict(part='Your turn', who='host',
             say='Your turn. You will see a few numbers from describe, and a limit. Look at the mean. Then look at the smallest value. What do you conclude?',
             screen="Mean and min with question marks, and a limit band. No answer shown. Fade out.",
             hold=4, pause=2.0),
    ]))
