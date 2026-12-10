# AI Usage Log

## Entry 1 Week 1 Lab
Tool: GitHub Copilot Chat

What I asked: Write a Python function average(grades) that returns the average of a list of numbers.

What it gave me: A Python function returning sum(grades) / len(grades) without checking if the list was empty.

What was wrong or missing: It did not handle an empty list ([]), causing a ZeroDivisionError instead of returning 0 as required 
by the lab rules.

How I checked it: I wrote unit tests in test_grades.py (normal list, single grade, empty list, and decimal grades) and ran python -m pytest.

What I changed: Added an `if not grades: return 0` guard at the start of average(grades) so empty lists return 0 and all pytest checks pass.