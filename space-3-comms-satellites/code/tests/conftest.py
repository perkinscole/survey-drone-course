import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.dirname(HERE)
sys.path.insert(0, CODE)
sys.path.insert(0, os.path.join(CODE, "tools"))
DATA = os.path.join(CODE, "data")
