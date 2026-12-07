from streamlit.testing.v1 import AppTest


def test_app_starts_without_error():
    at = AppTest.from_file("streamlit_app.py", default_timeout=120).run()
    assert not at.exception
