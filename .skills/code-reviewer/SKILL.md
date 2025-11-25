---
name: code-reviewer
description: Review code for best practices, potential bugs, and security issues.
---

# Code Reviewer Skill

## Description
This skill guides you through a comprehensive code review process. Use this when asked to review code or before finalizing changes.

## Checklist
1.  **Functionality**: Does the code do what it's supposed to do?
2.  **Readability**: Is the code easy to understand? Are variable names descriptive?
3.  **Complexity**: Is the logic too complex? Can it be simplified?
4.  **Error Handling**: Are exceptions handled gracefully?
5.  **Security**: Are there any obvious security vulnerabilities (e.g., hardcoded keys, injection risks)?
6.  **Testing**: Are there tests for the new code?

## Instructions
1.  Use `List Directory` to find the files to review.
2.  Use `File Read` to examine the content of the files.
3.  Use `Grep Search` to look for specific patterns if needed.
4.  Create a report in `REVIEW.md` listing your findings based on the checklist above.
5.  If critical issues are found, add them to `TODO.md` to be fixed.
