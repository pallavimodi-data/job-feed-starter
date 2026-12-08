from jobfeed.feed import load, search

JOBS = load()

def test_city_filter_ignores_case_and_alias():
    assert {j["city"] for j in search(JOBS, city="bangalore")} == {"Bengaluru"}

def test_role_filter_is_case_insensitive():
    out = search(JOBS, role_contains="ANALYST")
    assert out and all("analyst" in j["title"].lower() for j in out)

def test_newest_first():
    d = [j["posted_on"] for j in search(JOBS)]
    assert d == sorted(d, reverse=True)

def test_unknown_city_is_empty():
    assert search(JOBS, city="Atlantis") == []