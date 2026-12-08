"""Lets the tools import rocketlab when run from the code folder or from tools."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
