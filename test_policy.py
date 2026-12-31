import pytest
import app
from evaluate import evaluate
from QueryProcessor import process_user_query, UNKNOWN

@pytest.mark.parametrize("value", [" ", 2, None, []])
def test_bad_input(value):
    assert app.app.test_client().post('/api/query', json={'query':value}).status_code == 400

def test_empty():
    assert process_user_query('private', lambda _: [' '], None) == UNKNOWN

def test_error(monkeypatch, caplog):
    def fail(q):
        raise RuntimeError(q)
    monkeypatch.setattr(app, 'process_user_query', lambda q: process_user_query(q, fail))
    res = app.app.test_client().post('/api/query', json={'query':'private'})
    assert res.status_code == 503 and 'private' not in res.text + caplog.text
    assert 'status=error' in caplog.text

def test_context():
    assert process_user_query('q', lambda _: list('abcde'), lambda q,c:c).split() == '[1] a [2] b [3] c [4] d'.split()

def test_metrics():
    assert evaluate(lambda q: [])['hits'] == 0
    assert evaluate(answer=lambda q,c:'[9] invented')['exact_cited_extracts'] == 0
    assert evaluate()['abstentions'] == 2
