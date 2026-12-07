import os
import sys

CODE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for path in (CODE, os.path.join(CODE, "tools")):
    if path not in sys.path:
        sys.path.insert(0, path)
