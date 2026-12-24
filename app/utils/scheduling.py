from datetime import date, timedelta


def get_reattempt_options():
    """Calculate the next three available reattempt dates using Python."""
    today = date.today()

    return [
        (today + timedelta(days=offset)).isoformat()
        for offset in range(1, 4)
    ]
