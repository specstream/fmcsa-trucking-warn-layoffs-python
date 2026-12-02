"""US for-hire motor carriers with 5 or more power units on the FMCSA register: fleet, drivers, cargo, inspections and crashes.

    python recipes/for_hire_carriers.py
    python recipes/for_hire_carriers.py --list /data/carriers/type/for-hire/texas
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from specstream_lists import recipe  # noqa: E402

recipe('/data/carriers/type/for-hire', ['Legal name', 'City', 'State', 'Power units', 'Drivers', 'Cargo carried', 'Added by FMCSA', 'Crashes, 24 months'])
