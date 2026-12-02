"""US general freight carriers on the FMCSA register, by state and fleet size.

    python recipes/general_freight_carriers.py
    python recipes/general_freight_carriers.py --list /data/carriers/cargo/general-freight/texas/20-plus-power-units
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from specstream_lists import recipe  # noqa: E402

recipe('/data/carriers/cargo/general-freight', ['Legal name', 'City', 'State', 'Power units', 'Drivers', 'Operation', 'Added by FMCSA', 'Inspections, 24 months'])
