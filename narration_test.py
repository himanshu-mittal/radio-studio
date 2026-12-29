"""Radio Studio Hindi voice audition. Secrets are supplied by the calling environment."""
from pathlib import Path
import argparse
import os
import shutil
import subprocess
import sys

HELPER = Path('/opt/homebrew/bin/with-openai-key')

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Check the runtime and credential presence without network access')
    parser.add_argument('--voice', choices=['coral', 'marin', 'cedar'], default='cedar')
    parser.add_argument('--mode', choices=['realtime','speech'], default='speech')
    parser.add_argument('--out', type=Path)
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    runner = root / 'skills/hindi-business-shorts/audition.cjs'
    if not runner.exists():
        runner = root / 'audition.cjs'
    node = shutil.which('node')
    if not runner.is_file() or not node:
        parser.error('Install Radio Studio and Node.js 20+ with the project dependencies.')
    output = args.out or Path(f'narration-{args.mode}-{args.voice}.wav')
    if not args.check and (output.exists() or output.suffix != '.wav' or not output.parent.is_dir()):
        parser.error('Choose a new .wav file in an existing directory with --out.')
    if not os.environ.get('OPENAI_API_KEY','').strip():
        if (sys.platform == 'darwin' and os.access(HELPER, os.X_OK)
                and not os.environ.get('RADIO_HELPER_ATTEMPTED')):
            env = dict(os.environ, RADIO_HELPER_ATTEMPTED='1')
            return subprocess.call([str(HELPER),sys.executable,str(Path(__file__).resolve()),*sys.argv[1:]],env=env)
        parser.error('OPENAI_API_KEY unavailable. Use the Mac helper or inject a runtime secret. No request sent.')
    command = [node,str(runner)]
    if args.check:
        result = subprocess.call(command+['check'])
        if result == 0:
            print('Credential present. API access and billing have not been tested.')
        return result
    return subprocess.call(command+[args.mode,args.voice,str(output)])

if __name__ == '__main__':
    sys.exit(main())
