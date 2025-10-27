# static_code_analysis_PES2UG23CS400

1. Which issues were the easiest to fix, and which were the hardest? Why?

Easiest:
Style-related issues such as improper spacing, non–snake_case function names, and missing docstrings were the easiest to fix because they mainly required following PEP 8 conventions or adding brief explanations.

Hardest:
The hardest issue was removing the global variable and refactoring the code into a class-based design. This change required updating multiple functions and adjusting how data was shared, ensuring no functionality broke.

2. Did the static analysis tools report any false positives? If so, describe one example.

Yes, one false positive appeared for the use of the global variable — the tool flagged it as a potential bug, even though it was initially safe for this small script.
However, refactoring it into a class-based approach still improved maintainability and scalability.

3. How would you integrate static analysis tools into your actual software development workflow?

Integrate static analysis into both local development and continuous integration (CI):

Use tools like Flake8, Pylint, or Bandit to automatically run before every commit (pre-commit hooks).

Configure CI/CD pipelines (e.g., GitHub Actions) to run static analysis and prevent merging code with unresolved warnings.

Regularly review reports to maintain code quality and security across the team.

4. What tangible improvements did you observe in the code quality, readability, or potential robustness after applying the fixes?

Improved Readability: Consistent naming, spacing, and added docstrings made the code easier to understand and maintain.

Better Safety: Replacing eval() with ast.literal_eval() eliminated a major security risk.

Higher Robustness: Handling specific exceptions and using context managers (with open) reduced potential runtime and resource errors.

Enhanced Maintainability: Moving from global variables to a class-based structure improved modularity and long-term scalability.
