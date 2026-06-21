from project import category_completion_rate, overall_completion_rate, daily_average


def test_category_completion_rate():
    data = [
        {'category': 'Health', 'status': '0'},
        {'category': 'Growth', 'status': '1'}
    ]
    assert category_completion_rate(data) == {'Health': 0.0, 'Growth': 100.0}
    assert category_completion_rate([]) == {}

def test_overall_completion_rate():
    data = [
        {'status': '0'},
        {'status': '1'}
    ]
    assert overall_completion_rate(data) == 50.0
    assert overall_completion_rate([]) == 0.0

def test_daily_average():
    data = [
        {'date': '2026-01-01', 'status': '1'},
        {'date': '2026-01-01', 'status': '1'},
        {'date': '2026-01-01', 'status': '1'},
        {'date': '2026-01-02', 'status': '1'}
    ]
    assert daily_average(data) == 2.0
    assert daily_average([]) == 0.0
