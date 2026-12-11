# Quality Assurance Log

**Project:** RAMIL. — CCCS 101 E-Portfolio
**Testing Date:** December 9, 2026
**Browser:** Google Chrome
**Testing Environment:** Local development server (VS Code Live Server)

## 1. HTML Validation

Tool: W3C Nu HTML Checker

| HTML File        | Result                         |
| ---------------- | ------------------------------ |
| index.html       | Passed — No errors or warnings |
| about.html       | Passed — No errors or warnings |
| projects.html    | Passed — No errors or warnings |
| domains.html     | Passed — No errors or warnings |
| reflections.html | Passed — No errors or warnings |
| contact.html     | Passed — No errors or warnings |

## 2. CSS Validation

Tool: W3C CSS Validator

- Result: No errors found.
- Warnings: 2 warnings related to CSS variables that could not be statically checked because of their dynamic nature.

## 3. Responsive Design Testing

| Viewport Width | Result                  |
| -------------- | ----------------------- |
| 1280px         | Passed — Layout checked |
| 768px          | Passed — Layout checked |
| 375px          | Passed — Layout checked |
| 320px          | Passed — Layout checked |

## 4. Accessibility Review

**Standard:** WCAG 2.2 Level AA

| Test                    | Result | Notes                                                    |
|-------------------------|--------|----------------------------------------------------------|
| Keyboard navigation     | Passed | Interactive elements can be accessed using the keyboard. |
| Visible focus indicator | Passed | Focus indicator is visible during keyboard navigation.   |
| Skip navigation link    | Passed | Skip link moves focus to the main content.               |
| Button functionality    | Passed | Buttons perform their intended actions.                  |
| Navigation links        | Passed | Navigation links open the corresponding pages.           |
| Image alternative text  | Passed | Images checked for appropriate alternative text.         |
| Heading structure       | Passed | Heading hierarchy reviewed and verified.                 |
| Form labels             | Passed | Form fields checked for properly associated labels.      |
| Color contrast          | Passed | Text and background contrast verified.                   |
| Focus not obscured      | Passed | Keyboard focus remains visible and unobstructed.         |
| Target size             | Passed | Interactive elements checked for adequate target size.   |

## 5. Bug Report and Resolution Log

o accessibility or functional bugs were identified during the completed quality assurance testing. All reviewed checks passed, and no unresolved bugs remain.