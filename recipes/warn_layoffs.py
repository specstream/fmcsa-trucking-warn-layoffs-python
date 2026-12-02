"""US WARN layoff and closure notices from state workforce agencies, newest first.

    python recipes/warn_layoffs.py
    python recipes/warn_layoffs.py --list /data/layoffs/state/california
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from specstream_lists import recipe  # noqa: E402

recipe('/data/layoffs', ['Employer', 'City or location', 'State', 'Notice date', 'Effective date', 'Workers affected', 'Layoff or closure', 'Industry'])
