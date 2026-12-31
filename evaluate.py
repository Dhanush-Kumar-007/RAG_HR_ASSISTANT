"""Synthetic lexical baseline. Replace search and answer to evaluate other pipelines."""
import re
from time import perf_counter
from QueryProcessor import process_user_query, UNKNOWN

docs = [
    'Annual leave requires manager approval.',
    'Report sick leave to your supervisor.',
    'Submit travel expenses within 30 days.',
    'Remote work requires team approval.',
    'Return equipment on your last day.',
    'Report harassment to human resources.',
    'Health insurance starts after 30 days.',
    'Payroll runs monthly.',
    'Travel requires advance approval.',
    'Training expenses require receipts.',
]
cases = [
    ('Who approves annual leave?', 0), ('How to report sick leave?', 1),
    ('Travel expenses deadline?', 2), ('Remote work approval?', 3),
    ('When to return equipment?', 4), ('Where to report harassment?', 5),
    ('When does insurance start?', 6), ('Payroll schedule?', 7),
    ('Travel approval?', 8), ('Training expenses?', 9),
    ('How often am I paid?', 7), ('Office parking?', None), ('Childcare subsidy?', None),
]

def terms(s):
    return set(re.findall('[a-z]+', s.lower())) - set('who how to when does where your on the'.split())

def lexical(q):
    ranked = sorted(docs, key=lambda d: len(terms(q) & terms(d)), reverse=True)
    return [d for d in ranked if terms(q) & terms(d)][:4]

def evaluate(search=lexical, answer=lambda q, context: context.splitlines()[0]):
    ranks, abstained, supported, timings = [], 0, 0, []
    for q, target in cases:
        found = []
        def track(query):
            found.extend(search(query)[:4])
            return found
        start = perf_counter()
        result = process_user_query(q, track, answer)
        timings.append((perf_counter()-start)*1000)
        if target is None:
            abstained += result == UNKNOWN
            continue
        expected = docs[target]
        ranks.append(1/(found.index(expected)+1) if expected in found else 0)
        supported += any(result == f"[{i}] {expected}" and d == expected
                         for i,d in enumerate(found, 1))
    return dict(queries=len(cases), hits=sum(bool(r) for r in ranks), labeled=len(ranks),
                recall_at_4=sum(bool(r) for r in ranks)/len(ranks), mrr=sum(ranks)/len(ranks),
                exact_cited_extracts=supported, abstentions=abstained, max_ms=max(timings))

if __name__ == '__main__':
    print(evaluate())
