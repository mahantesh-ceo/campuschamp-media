# CANONICAL SOURCE for the Line by Line chapter 5.4 script.
# Edit here, never in 5-4/*.md or 5-4/episodes.json: build.py 5-4 regenerates both.
# Beat fields are the same as episodes_src.py (chapter 1.1). Film map: ../5-4/beats.md.
# Video budget (founder, 2026-12-15): one concept film for the lesson, on bite c4.

ORDER = ['c4']
SINGLE_QUANTITIES = {('eight', 'four'), ('two', 'three'), ('twenty', 'eight')}


def check_lesson(lesson, run):
    """The film's stated check must be the check its bite carries in content/bp101t/5-4/en.json,
    and the film must never show the programs of that lesson's checks or practice tasks."""
    problems = []
    bites = {b['id']: b for b in lesson.get('bites', [])}
    for ep in EPISODES:
        q = (bites.get(ep['bite'], {}).get('check') or {}).get('q')
        if q and q not in ep['check']:
            problems.append(f"{ep['bite']}: episode check does not quote the bite's question {q!r}")
        for b in ep['beats']:
            for spoiler in ('10.0', '20.0', '[6, 4]'):
                if spoiler in b.get('code', '') or spoiler in ''.join(b.get('out', [])):
                    problems.append(f"{ep['bite']}: code uses {spoiler}, which the student must work out")
    return problems


EPISODES = []

T = 'times = [0, 1, 2, 5]\nconc = [0, 6, 8, 4]\n'
L = T + 'auc = 0\nfor i in range(3):\n    w = times[i+1] - times[i]\n    sides = conc[i] + conc[i+1]\n    area = w * sides / 2\n    auc = auc + area\n'

EPISODES.append(dict(
    bite='c4', title='AUC: how much medicine did the body get?',
    idea='The area under the concentration curve tells how much drug the body was exposed to over time. Cut the area into strips between the samples; each strip is width times the sum of both sides, divided by 2; add the strips up.',
    check='MCQ: "This is the area of one strip, from 2 h to 4 h. What does it print?"',
    covers='explanation: why the peak alone is not enough, AUC, the trapezoidal rule, strips of unequal width, the loop, np.trapezoid(), the unit, fill_between (c4); exam note.',
    setting='Two tablets with the same peak, but a different time in the blood. Then one curve with four samples. Narrator only.',
    beats=[
        dict(part='Two tablets', who='host',
             say='Here are two tablets with the same medicine. After swallowing, we measure how much is in the blood. Both tablets reach the same peak. So, are they equally good?',
             screen="Two concentration curves with the same highest point; the second one falls much faster."),
        dict(part='Two tablets', who='host',
             say='Look again. The first curve comes down slowly. The second curve falls fast. So the body gets much more from the first tablet. The peak alone does not tell you that.',
             screen="The areas under both curves fill with colour: a large area and a small one."),
        dict(part='The area', who='host',
             say='The area under the curve does. It counts how strong, and also how long. In pharmacy it is called A U C, area under the curve.',
             screen="The area glows. Up: how strong. Along: how long. NEW WORD: AUC."),
        dict(part='Strips', who='host',
             say='But how do you measure such a crooked area? You cut it into strips. We have four blood samples. Between them there are three strips.'.replace('We have four blood samples. Between them there are three strips.', 'From every blood sample, cut straight down. Between the samples, you get a strip.'),
             screen="Samples at 0, 1, 2 and 5 hours. Vertical cuts; three strips slide apart."),
        dict(part='Strips', who='host',
             say='Take the middle strip. Its left side is six high. Its right side is eight high. The top is slanted. So which height do we take?',
             screen="The strip from 1 h to 2 h large: 6 on the left, 8 on the right."),
        dict(part='Strips', who='host',
             say='We take the middle of both sides. Add the sides, and divide by two. That gives seven. The piece on top fits exactly into the gap.',
             screen="The corner above 7 is cut off and turns into the gap: a rectangle, 7 high."),
        dict(part='Strips', who='host',
             say='Then times the width. The width is a single hour, so the area is seven. The last strip is wider. It begins at hour two, and it is three hours wide. Make a guess. How big is its area?',
             screen="Strip 2 done: 7. The last strip glows, 3 hours wide, sides 8 and 4. A held pause."),
        dict(part='Strips', who='host',
             say='The sides are eight and four. Their middle is six. Times three hours, that is eighteen. Every strip needs its own width.',
             screen="(8 + 4) / 2 = 6; 6 x 3 = 18."),
        dict(part='In Python', who='host',
             say='Now in Python. The times and the concentrations are two lists. The loop goes from strip to strip.',
             screen="times, conc, auc = 0 and the for line type in.",
             code=T + 'auc = 0\nfor i in range(3):\n    w = times[i+1] - times[i]', hl=4),
        dict(part='In Python', who='host',
             say='The width is the next time minus this time. Next, we add both sides together. Width times sides, divided by two. And that goes on top of the sum.',
             screen="width, sides and auc lines glow in turn.",
             code=L, hl=7),
        dict(part='In Python', who='host',
             say='The first strip gives three. Then we add the seven, and then the eighteen. The whole area is twenty-eight.',
             screen="The strips fill one after another: 3, 10, 28. Output: 28.0.",
             code=L + 'print(auc)', hl=9,
             out=['28.0']),
        dict(part='In Python', who='host',
             say='NumPy can do all this in a single line. The command is called trapezoid. First the heights, then the times. In old programs you will find another name for it, trapz. The newest NumPy does not know that name any more.',
             screen="np.trapezoid(conc, times) prints 28.0; np.trapz is crossed out.",
             code='import numpy as np\n\n' + T + 'print(np.trapezoid(conc, times))', hl=5,
             out=['28.0']),
        dict(part='Why it matters', who='host',
             say='Why is this so important? A cheaper copy of a medicine must give the body as much as the original. So in the study, the area and the peak of both are compared.',
             screen="Original and generic tablet; peak and area side by side."),
        dict(part='Exam note', who='host',
             say='For the exam, remember this. A U C is the area under the curve. A strip is its width, times both sides added, divided by two. And in the end you add up all the strips.',
             screen="EXAM NOTE sticky: AUC, a strip, the sum."),
        dict(part='Your turn', who='host',
             say='Your turn. You will see a little program with a single strip. Find the width. Find both sides. Then work out the area on paper. What does it print?',
             screen="A strip with question marks at width and sides. No answer shown. Fade out.",
             hold=4, pause=2.0),
    ]))
