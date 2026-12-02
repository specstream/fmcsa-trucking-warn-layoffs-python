"""US hazardous materials carriers on the FMCSA register, with roadside inspections, out of service orders and crashes over 24 months.

    python recipes/hazmat_carriers.py
    python recipes/hazmat_carriers.py --list /data/carriers/type/hazmat/texas/50-plus-power-units
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from specstream_lists import recipe  # noqa: E402

recipe('/data/carriers/type/hazmat', ['Legal name', 'City', 'State', 'Power units', 'Drivers', 'Inspections, 24 months', 'Vehicle out of service orders, 24 months', 'Crashes, 24 months'])
