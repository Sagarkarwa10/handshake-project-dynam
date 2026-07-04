import json
from collections import Counter
from pathlib import Path

REPORT = Path("/app/report.json")
LOG = Path("/app/access.log")


def expected_values():
    """Compute the expected summary directly from access.log."""
    requests = 0
    clients = Counter()
    pages = Counter()

    with LOG.open() as f:
        for line in f:
            parts = line.split()
            if len(parts) < 7:
                continue

            requests += 1
            clients[parts[0]] += 1
            pages[parts[6]] += 1

    return {
        "total_requests": requests,
        "clients": sorted(clients.keys()),
        "most_popular_page": pages.most_common(1)[0][0],
    }


def load_report():
    assert REPORT.exists(), "report.json was not created."

    with REPORT.open() as f:
        return json.load(f)


def test_report_exists():
    """Success criterion: Save the findings to report.json."""
    assert REPORT.exists()


def test_total_requests():
    """Success criterion: Report the total number of requests."""
    report = load_report()
    expected = expected_values()

    assert report["total_requests"] == expected["total_requests"]


def test_clients():
    """Success criterion: Report the clients involved."""
    report = load_report()
    expected = expected_values()

    assert sorted(report["clients"]) == expected["clients"]


def test_popular_page():
    """Success criterion: Report which page was most popular."""
    report = load_report()
    expected = expected_values()

    assert report["most_popular_page"] == expected["most_popular_page"]