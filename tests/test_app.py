from pathlib import Path

from streamlit.testing.v1 import AppTest

APP = Path(__file__).resolve().parents[1] / "streamlit_app.py"


def test_app_starts_without_error():
    at = AppTest.from_file(str(APP), default_timeout=120).run()
    assert not at.exception
