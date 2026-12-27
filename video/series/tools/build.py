"""Build the Line by Line scripts for one chapter from its canonical source.

Run from anywhere, with Python 3.14 (the app's runtime; error text differs in other versions):
    python3.14 -I video/series/tools/build.py          # chapter 1-1, from episodes_src.py
    python3.14 -I video/series/tools/build.py 1-2      # chapter 1-2, from episodes_src_1_2.py
It
- runs every code block through runner_copy.py and fails on any output that differs from Python,
- checks the practice tasks against content/bp101t/<chapter>/en.json,
- flags spoken sentences with more than one number and banned words,
- times each beat at 120 words per minute plus pauses,
- writes video/series/<chapter>/<bite>.md and video/series/<chapter>/episodes.json.
Exit code 1 if any check fails (files are still written so you can inspect them).
"""
import json, re, sys, os, importlib.util
import contextlib, tempfile
sys.dont_write_bytecode = True  # keep video/series/tools free of __pycache__

HERE = os.path.dirname(os.path.abspath(__file__))
SERIES = os.path.dirname(HERE)
CHAPTER = sys.argv[1] if len(sys.argv) > 1 else '1-1'
if not re.fullmatch(r'\d+-\d+', CHAPTER):
    sys.exit(f"chapter must look like 1-2, got {CHAPTER!r}")
LABEL = CHAPTER.replace('-', '.')
SRC_NAME = 'episodes_src.py' if CHAPTER == '1-1' else f"episodes_src_{CHAPTER.replace('-', '_')}.py"
OUT = os.path.join(SERIES, CHAPTER)
LESSON = os.path.join(os.path.dirname(os.path.dirname(SERIES)), 'content', 'bp101t', CHAPTER, 'en.json')
sys.path.insert(0, HERE)
from runner_copy import run  # noqa: E402

spec = importlib.util.spec_from_file_location('episodes_src', os.path.join(HERE, SRC_NAME))
src = importlib.util.module_from_spec(spec); spec.loader.exec_module(src)

WPM = 120
# The full planned order; a chapter in progress builds a prefix of it, one approved episode at a time.
ORDER = getattr(src, 'ORDER', ['c1', 'c2', 'c3', 'c4', 'w1', 'e1', 'p1', 'p2', 'p3', 'r2'])
SPEAKER_NAME = {'host': 'Narrator', 'narrator': 'Narrator', 'meera': 'Meera', 'leela': "Leela ma'am"}


def voices(ep):
    """Who speaks in this episode, in order of first line, from the beats themselves."""
    names = list(dict.fromkeys(SPEAKER_NAME.get(b['who'], b['who']) for b in ep['beats'] if b.get('say')))
    return 'Narrator only.' if names == ['Narrator'] else ', '.join(names) + '.'
NUMWORDS = r"\b(zero|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|twenty|thirty|forty|fifty|hundred|thousand|lakh|half|twice)\b|\d+"
SINGLE_QUANTITIES = {('five', 'hundred'), ('two', 'hundred', 'fifty'),  # one number said in words
                     ('one', 'ten', 'one')}  # c1: 'one step ... ten tablets instead of one', the wrong dose against the right one
SINGLE_QUANTITIES |= set(getattr(src, 'SINGLE_QUANTITIES', ()))
# retired names are stored reversed so they never appear in the repo as written
BANNED = [w[::-1] for w in ('rahomlug', 'milas', 'noos gnimoc', 'totlagab', 'ppastahw', 'noitanod')]
# Learners binge several episodes in one sitting, so narration never says 'today' (founder, 2026-12-13).
TODAY_PENDING = set()

problems, notes = [], []

if sys.version_info[:2] != (3, 14):
    problems.append(f"build must run on Python 3.14 (the app runtime); this is {sys.version.split()[0]}")

def words(s):
    return len(re.findall(r"[A-Za-z0-9']+", s))

def beat_seconds(b):
    speak = words(b.get('say', '')) / (WPM / 60.0)
    return max(b.get('hold', 0), speak + 0.4) + b.get('pause', 0.6)

def fmt(t):
    t = int(round(t))
    return f"{t // 60}:{t % 60:02d}"

def check_numbers(bid, say):
    for sent in re.split(r'(?<=[.?!])\s+', say):
        hits = tuple(m.group(0).lower() for m in re.finditer(NUMWORDS, sent, re.I))
        if len(hits) > 1 and hits not in SINGLE_QUANTITIES:
            problems.append(f"{bid}: {len(hits)} number-words in one sentence: {sent!r} -> {hits}")

# A beat with typed=[...] runs with those answers given to input(), echoed after the prompt as a screen shows them.
ECHO = "_answers = {!r}\ndef input(prompt=''):\n    answer = _answers.pop(0)\n    print(f'{{prompt}}{{answer}}')\n    return answer\n"


def verify_outputs(ep):
    groups, cur = [], None
    for b in ep['beats']:
        code = b.get('code')
        if code is None:
            cur = None; continue
        if cur is None or cur['code'] != code or cur['typed'] != b.get('typed'):
            cur = {'code': code, 'typed': b.get('typed'), 'beats': []}; groups.append(cur)
        cur['beats'].append(b)
    for g in groups:
        for b in g['beats']:
            if 'hl' in b and b['hl'] > len(g['code'].split('\n')):
                problems.append(f"{ep['bite']}: highlight {b['hl']} beyond code length")
        revealed = [line for b in g['beats'] for line in b.get('out', [])]
        if not revealed:
            continue
        # An episode with files={name: text} runs in an empty folder that holds those files.
        with tempfile.TemporaryDirectory() as folder, contextlib.chdir(folder):
            for name, text in ep.get('files', {}).items():
                with open(name, 'w', encoding='utf-8') as fh: fh.write(text)
            actual = run((ECHO.format(g['typed']) if g['typed'] else '') + g['code']).rstrip('\n').split('\n')
        if revealed != actual:
            problems.append(f"{ep['bite']}: output mismatch for code {g['code']!r}\n  shown:  {revealed}\n  python: {actual}")

# practice tasks must match the lesson exactly
lesson = json.load(open(LESSON))
tasks = {t['id']: t for t in lesson['tasks']}
if hasattr(src, 'check_lesson'):
    problems += src.check_lesson(lesson, run)
else:
    if tasks['t1']['expectedOutput'] != src.HELLO_TARGET: problems.append('p1 target differs from en.json t1')
    if tasks['t2']['expectedOutput'] != src.LABEL_TARGET: problems.append('p2 label differs from en.json t2')
    if tasks['t3']['starterCode'] != src.CODE_P3_STARTER: problems.append('p3 starter differs from en.json t3')
    if run(tasks['t2']['solution']).rstrip('\n') != src.LABEL_TARGET: problems.append('t2 solution does not print the label')

eps = {e['bite']: e for e in src.EPISODES}
if list(eps) != ORDER[:len(eps)]:
    problems.append(f"episode order {list(eps)} is not the start of {ORDER}")
ORDER = list(eps)

episodes_json, stats = [], []
for num, bite in enumerate(ORDER, 1):
    ep = eps[bite]
    verify_outputs(ep)
    t, rows, jbeats, total_words = 0.0, [], [], 0
    for i, b in enumerate(ep['beats'], 1):
        bid = f"{bite}-{i:02d}"
        say = b.get('say', '')
        if b['who'] not in SPEAKER_NAME:
            problems.append(f"{bid}: unknown speaker {b['who']}")
        check_numbers(bid, say)
        blob = (say + ' ' + b['screen']).lower()
        for w in BANNED:
            if w in blob:
                problems.append(f"{bid}: banned word {w!r}")
        if re.search(r"\btoday\b", say, re.I) and (CHAPTER, bid) not in TODAY_PENDING:
            problems.append(f"{bid}: narration says 'today'; learners watch several episodes at once")
        d = beat_seconds(b)
        rows.append((bid, t, t + d, b))
        jb = {'id': bid, 'speaker': b['who'], 'say': say, 'screen': b['screen']}
        if 'code' in b: jb['code'] = b['code']
        if 'hl' in b: jb['highlight'] = b['hl']
        if 'out' in b: jb['output'] = '\n'.join(b['out'])
        jb.update(part=b.get('part', ''), start=round(t, 1), seconds=round(d, 1))
        jbeats.append(jb)
        t += d
        total_words += words(say)
    stats.append((bite, ep['title'], total_words, t))
    episodes_json.append({'bite': bite, 'episode': num, 'title': ep['title'], 'idea': ep['idea'],
                          'check': ep['check'], 'covers': ep['covers'], 'setting': ep['setting'],
                          'words': total_words, 'seconds': round(t), 'beats': jbeats})

    md = [f"# Line by Line · Chapter {LABEL} · Episode {num} ({bite}): {ep['title']}\n",
          f"> Generated from `../tools/{SRC_NAME}` by `../tools/build.py`. Edit the source, not this file.\n",
          f"- **One idea:** {ep['idea']}",
          f"- **Prepares for the check:** {ep['check']}",
          f"- **Covers:** {ep['covers']} (full map: `beats.md`)",
          f"- **Setting:** {ep['setting']}",
          f"- **Length:** {total_words} spoken words, about {fmt(t)} with pauses and holds (timed at {WPM} wpm).",
          f"- **Voices:** {voices(ep)}",
          "- **Conventions:** see `../story-bible.md` (amber bar = the interpreter; Output strip; notebook cards; EXAM NOTE sticky; pink slips). Code output is exactly what the Campus Champ runner prints (Python 3.14, file `program.py`).\n",
          "---\n"]
    for bid, a, z, b in rows:
        md.append(f"### {fmt(a)}–{fmt(z)} · `{bid}` · {b.get('part', '')}\n")
        md.append(f"**{SPEAKER_NAME[b['who']]}:** \"{b['say']}\"\n" if b.get('say') else "*(no narration)*\n")
        md.append(f"**On screen:** {b['screen']}\n")
        if 'code' in b:
            hl = f" (highlight line {b['hl']})" if 'hl' in b else ''
            md.append(f"Code on screen{hl}:\n\n```python\n{b['code']}\n```\n")
        if 'out' in b:
            md.append("Output revealed at this beat:\n\n```text\n" + '\n'.join(b['out']) + "\n```\n")
    with open(os.path.join(OUT, f"{bite}.md"), 'w') as f:
        f.write('\n'.join(md).rstrip() + '\n')

with open(os.path.join(OUT, 'episodes.json'), 'w') as f:
    json.dump(episodes_json, f, ensure_ascii=False, indent=1)
    f.write('\n')

print('bite  words  time  title')
for bite, title, w, t in stats:
    print(f"{bite:5} {w:5}  {fmt(t):>5}  {title}")
print(f"total {sum(s[2] for s in stats)} words, {fmt(sum(s[3] for s in stats))}")
speak = {}
for e in episodes_json:
    for b in e['beats']:
        if b['say']:
            speak.setdefault(e['bite'], {}).setdefault(b['speaker'], 0)
            speak[e['bite']][b['speaker']] += 1
print('spoken lines:', {k: v for k, v in speak.items()})
print('\nPROBLEMS:' if problems else '\nall checks passed')
for p in problems:
    print(' -', p)
sys.exit(1 if problems else 0)
