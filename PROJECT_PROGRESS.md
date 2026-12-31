
On 10 synthetic policies, a keyword baseline retrieved the expected passage in the top four for 10 of 11 answerable queries. It missed “How often am I paid?” because the passage said “Payroll runs monthly.” An extractive stand-in abstained on both unsupported queries. These results measure the offline baseline only. Eight pytest checks passed.
Reproduce: python -m pytest -q test_policy.py then python evaluate.py with Flask and pytest installed
