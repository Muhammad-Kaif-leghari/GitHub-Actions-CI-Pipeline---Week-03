from app import start_app

def test_sample():
    # This checks if 1 + 1 equals 2 (Basic sanity check)
    assert 1 + 1 == 2
    # This checks if your app returns the correct message
    assert start_app() == "App is running successfully!"