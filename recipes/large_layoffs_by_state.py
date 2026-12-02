"""WARN notices of 100 or more workers in one state, with employer, date and industry.

    python recipes/large_layoffs_by_state.py
    python recipes/large_layoffs_by_state.py --list /data/layoffs/state/california/100-plus-workers
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from specstream_lists import recipe  # noqa: E402

recipe('/data/layoffs/state/texas/100-plus-workers', ['Employer', 'City or location', 'Notice date', 'Effective date', 'Workers affected', 'Layoff or closure', 'Industry', 'State agency'])
