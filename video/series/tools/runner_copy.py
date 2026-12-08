# Mirrors test-pathway/src/lib/pythonRunner.ts: stdout, then the clean traceback (program.py frames only).
import sys, io, traceback as _tb, linecache as _lc
def run(code):
    out = io.StringIO(); old = sys.stdout; sys.stdout = out
    tb = ''
    try:
        _lc.cache['program.py'] = (len(code), None, code.splitlines(True), 'program.py')
        exec(compile(code, 'program.py', 'exec'), {'__name__': '__main__'})
    except BaseException as e:
        frames = [f for f in _tb.extract_tb(e.__traceback__) if f.filename == 'program.py']
        tb = ''.join(_tb.TracebackException(type(e), e, e.__traceback__).format_exception_only())
        if frames:
            tb = 'Traceback (most recent call last):\n' + ''.join(_tb.format_list(frames)) + tb
    finally:
        sys.stdout = old
    return out.getvalue() + tb
if __name__ == '__main__':
    import json
    for name, code in json.load(open(sys.argv[1])):
        print('=====', name); print(repr(code)); print('-----'); print(run(code), end=''); print('=====END')
