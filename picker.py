"""Interactive selection for CPT. Never choose implicitly when ambiguous."""
import os
import shutil
import subprocess
import sys


def choose(paths, cwd, action, parser):
    choices = {str(path.relative_to(cwd)): path for path in sorted(paths)}
    if not (sys.stdin.isatty() and sys.stderr.isatty()):
        parser.error('Specify a problem path in non-interactive mode:\n  ' +
                     '\n  '.join(choices))
    try:
        fzf = shutil.which('fzf')
        if fzf and os.environ.get('TERM') != 'dumb':
            env = os.environ.copy()
            for key in ('FZF_DEFAULT_OPTS', 'FZF_DEFAULT_OPTS_FILE'):
                env.pop(key, None)
            result = subprocess.run(
                [fzf, '--read0', '--print0', '--no-multi', '--layout=reverse',
                 '--prompt', action.capitalize() + ' problem > ',
                 '--header', 'Type to search | Enter selects | Esc cancels'],
                input='\0'.join(choices).encode(), stdout=subprocess.PIPE, env=env)
            if result.returncode in (1, 130):
                sys.exit(130)
            if result.returncode == 0:
                return choices[result.stdout.decode().rstrip('\0')]
        print('Select a problem to '+action+':', file=sys.stderr)
        for i, label in enumerate(choices, 1):
            print(f'  {i}. {label}', file=sys.stderr)
        while True:
            print(f'Choose [1-{len(choices)}] or q to cancel: ', end='',
                  file=sys.stderr, flush=True)
            answer = input().strip()
            if answer.lower() == 'q':
                sys.exit(130)
            if answer in map(str, range(1, len(choices)+1)):
                return list(choices.values())[int(answer)-1]
    except (EOFError, KeyboardInterrupt):
        sys.exit(130)
