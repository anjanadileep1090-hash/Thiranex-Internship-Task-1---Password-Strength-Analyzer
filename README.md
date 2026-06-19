# Password Strength Analyzer

## Description
A modern, dark-themed Tkinter application that analyzes password strength, provides improvement suggestions, offers a secure password generator, and prevents reuse by tracking password history.

## Features
- Dark theme with blue accents
- Password input with show/hide toggle 🔒
- Analyze password strength and percentage 📊
- Suggestions for improvement and security tips 🛡
- Visual strength meter using `ttk.Progressbar`
- Generate secure random passwords
- Store analyzed passwords in `password_history.txt` and warn on reuse
- Buttons: Analyze, Reset, Generate Strong Password, Exit

## Technologies Used
- Python 3 (standard library)
- Tkinter (GUI)
- `secrets` module for secure random password generation

## How to Run
1. Ensure Python 3 is installed.
2. Open a terminal in the project root folder.
3. Run:

```bash
python main.py
```

No additional packages are required. See `requirements.txt` for notes.

## Sample Output
- The GUI window titled "Password Strength Analyzer" (700x500)
- Strength meter shows Weak/Medium/Strong with color changes and percentage
- Suggestions and security tips displayed below the results

## GitHub Repository
Add repository link here when available.

---

Developed for Thiranex Internship Task
