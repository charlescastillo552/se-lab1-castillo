## Reflection
1. **What did the AI get right, and what did it get wrong or leave out?**
   GitHub Copilot correctly generated the core arithmetic logic (`sum(grades) / len(grades)`) for standard lists of numbers and single-item lists. However, it left out a check for an empty list, which caused a `ZeroDivisionError` instead of returning `0` as required by the lab instructions.

2. **Why should you write tests before trusting AI-generated code?**
   AI-generated code often works for typical inputs while missing edge cases or project-specific constraints. Writing tests first gives you a reliable way to verify behavior and catch hidden bugs before integrating the code into your project.

3. **Why does it matter that your commits show your real name and email?**
   Configuring your real name and GitHub email links every commit directly to your account, ensuring clear accountability and proper credit when working on a team. It also builds an accurate, verifiable history of your work for instructors and future employers.