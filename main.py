"""
Password Strength Analyzer
Author: Generated for Thiranex Internship Task

This script creates a Tkinter GUI that analyzes password strength,
provides suggestions, generates secure passwords, and stores password
history to prevent reuse.

Run: python main.py
"""

import os
import re
import secrets
import string
import tkinter as tk
from tkinter import ttk, messagebox


class PasswordStrengthAnalyzer:
    """Main application class for the Password Strength Analyzer GUI."""

    def __init__(self, root):
        self.root = root
        self.root.title("Password Strength Analyzer")
        self.root.geometry("700x500")
        self.root.resizable(False, False)

        # Colors and styling
        self.bg_color = "#0f1720"  # dark background
        self.card_color = "#141922"
        self.accent = "#1e90ff"  # blue accent
        self.text_color = "#e6eef6"
        self.warn_color = "#ff6b6b"
        self.root.configure(bg=self.bg_color)

        # Password history file
        self.history_file = os.path.join(os.path.dirname(__file__), "password_history.txt")

        # UI setup
        self._setup_style()
        self._build_ui()

    def _setup_style(self):
        """Configure ttk styles for dark theme and progress bar."""
        style = ttk.Style(self.root)
        style.theme_use("clam")

        # Frame/Label style using background
        style.configure("TFrame", background=self.card_color)
        style.configure("TLabel", background=self.card_color, foreground=self.text_color)
        style.configure("TButton", background=self.card_color, foreground=self.text_color)

        # Progressbar color: we will change the trough and bar colors
        style.configure("blue.Horizontal.TProgressbar", troughcolor="#1b2430", background=self.accent, thickness=20)

    def _build_ui(self):
        """Build all UI components."""
        # Title
        title = tk.Label(self.root, text="Password Strength Analyzer", font=("Helvetica", 20, "bold"), bg=self.bg_color, fg=self.accent)
        title.pack(pady=(12, 6))

        subtitle = tk.Label(self.root, text="🔒 Enter your password below to analyze its strength", font=("Helvetica", 10), bg=self.bg_color, fg=self.text_color)
        subtitle.pack(pady=(0, 12))

        # Main card frame
        card = ttk.Frame(self.root)
        card.pack(padx=20, pady=6, fill=tk.BOTH, expand=False)

        # Password input row
        input_row = ttk.Frame(card)
        input_row.pack(fill=tk.X, padx=12, pady=12)

        label = ttk.Label(input_row, text="🔒 Password Input:", font=("Helvetica", 11))
        label.grid(row=0, column=0, sticky=tk.W)

        self.password_var = tk.StringVar()
        self.entry = tk.Entry(input_row, textvariable=self.password_var, show="•", font=("Consolas", 12), bg="#0b1116", fg=self.text_color, insertbackground=self.text_color, relief=tk.FLAT)
        self.entry.grid(row=0, column=1, padx=(8, 6), ipadx=6, ipady=6, sticky=tk.EW)
        input_row.columnconfigure(1, weight=1)

        self.showing = False
        self.show_btn = tk.Button(input_row, text="Show", command=self.toggle_show, bg=self.card_color, fg=self.text_color, relief=tk.FLAT)
        self.show_btn.grid(row=0, column=2, padx=(6, 0))

        # Button row
        btn_row = ttk.Frame(card)
        btn_row.pack(fill=tk.X, padx=12)

        analyze_btn = tk.Button(btn_row, text="Analyze Password", command=self.analyze_password, bg=self.accent, fg="#0a0a0a", relief=tk.FLAT)
        analyze_btn.pack(side=tk.LEFT, padx=(0, 8), ipadx=8, ipady=6)

        gen_btn = tk.Button(btn_row, text="Generate Strong Password", command=self.generate_password, bg="#18a999", fg="#0a0a0a", relief=tk.FLAT)
        gen_btn.pack(side=tk.LEFT, padx=(0, 8), ipadx=8, ipady=6)

        reset_btn = tk.Button(btn_row, text="Reset", command=self.reset, bg="#f0ad4e", fg="#0a0a0a", relief=tk.FLAT)
        reset_btn.pack(side=tk.LEFT, padx=(0, 8), ipadx=8, ipady=6)

        exit_btn = tk.Button(btn_row, text="Exit", command=self.confirm_exit, bg=self.warn_color, fg="#0a0a0a", relief=tk.FLAT)
        exit_btn.pack(side=tk.RIGHT, padx=(8, 0), ipadx=8, ipady=6)

        # Strength display
        res_frame = ttk.Frame(card)
        res_frame.pack(fill=tk.BOTH, padx=12, pady=(12, 8))

        strength_label = ttk.Label(res_frame, text="📊 Strength Meter:", font=("Helvetica", 11))
        strength_label.grid(row=0, column=0, sticky=tk.W)

        self.strength_var = tk.StringVar(value="-")
        self.strength_display = ttk.Label(res_frame, textvariable=self.strength_var, font=("Helvetica", 11, "bold"))
        self.strength_display.grid(row=0, column=1, sticky=tk.W, padx=(8, 0))

        self.percent_var = tk.StringVar(value="0%")
        percent_label = ttk.Label(res_frame, textvariable=self.percent_var, font=("Helvetica", 11))
        percent_label.grid(row=0, column=2, sticky=tk.E)

        # Progress bar
        self.progress = ttk.Progressbar(res_frame, style="blue.Horizontal.TProgressbar", orient=tk.HORIZONTAL, length=420, mode="determinate")
        self.progress.grid(row=1, column=0, columnspan=3, pady=(8, 0))

        # Suggestions / Tips
        sugg_frame = ttk.Frame(card)
        sugg_frame.pack(fill=tk.BOTH, padx=12, pady=(12, 6))

        sugg_label = ttk.Label(sugg_frame, text="🛡 Security Suggestions:", font=("Helvetica", 11))
        sugg_label.pack(anchor=tk.W)

        self.suggestions = tk.Text(sugg_frame, height=6, wrap=tk.WORD, bg="#0b1116", fg=self.text_color, bd=0, highlightthickness=0, font=("Helvetica", 10))
        self.suggestions.pack(fill=tk.BOTH, pady=(6, 0))
        self.suggestions.insert(tk.END, "Use the 'Analyze Password' button to evaluate strength. Suggestions will appear here.\n")
        self.suggestions.config(state=tk.DISABLED)

        # Security tips footer
        tips_frame = ttk.Frame(self.root)
        tips_frame.pack(fill=tk.X, padx=20, pady=(8, 4))

        tips = [
            "Use a unique password for every account.",
            "Prefer longer passphrases with a mix of character types.",
            "Consider using a password manager for secure storage.",
        ]
        tips_label = tk.Label(tips_frame, text="🛡 Security Tips: " + " | ".join(tips), font=("Helvetica", 9), bg=self.bg_color, fg="#b9c6d6")
        tips_label.pack(anchor=tk.W)

        # Footer
        footer = tk.Label(self.root, text="Developed for Thiranex Internship Task", font=("Helvetica", 9), bg=self.bg_color, fg="#7f8a93")
        footer.pack(side=tk.BOTTOM, pady=(6, 8))

    def toggle_show(self):
        """Toggle show/hide for password entry."""
        self.showing = not self.showing
        if self.showing:
            self.entry.config(show="")
            self.show_btn.config(text="Hide")
        else:
            self.entry.config(show="•")
            self.show_btn.config(text="Show")

    def analyze_password(self):
        """Analyze password and update UI with results, suggestions, and history checks."""
        pwd = self.password_var.get() or ""
        try:
            checks = self._password_checks(pwd)
            passed = sum(checks.values())

            # Determine strength category
            if passed == 5:
                strength = "Strong"
                color = "#2ecc71"  # green
                percent = 100
                bar_val = 100
            elif 3 <= passed < 5:
                strength = "Medium"
                color = "#f39c12"  # orange
                percent = int((passed / 5) * 100)
                bar_val = 70
            else:
                strength = "Weak"
                color = "#e74c3c"  # red
                percent = int((passed / 5) * 100)
                bar_val = 30

            # Update UI
            self.strength_var.set(strength)
            self.strength_display.config(foreground=color)
            self.percent_var.set(f"{percent}%")
            self.progress['value'] = bar_val

            # Build suggestions
            suggestions = self._build_suggestions(pwd, checks)

            # Check reuse
            reused = self._check_reuse(pwd)
            if reused:
                suggestions = "Warning: This password was used before.\n" + suggestions

            self._write_suggestions(suggestions)

            # Save to history (append even if weak to track reuse) if pwd non-empty
            if pwd:
                self._append_history(pwd)

        except Exception as e:
            messagebox.showerror("Error", f"An error occurred during analysis: {e}")

    def _password_checks(self, pwd: str) -> dict:
        """Perform requirement checks and return dict mapping rule->bool."""
        checks = {
            'length': len(pwd) >= 8,
            'upper': bool(re.search(r'[A-Z]', pwd)),
            'lower': bool(re.search(r'[a-z]', pwd)),
            'digit': bool(re.search(r'[0-9]', pwd)),
            'special': bool(re.search(r'[^A-Za-z0-9]', pwd)),
        }
        return checks

    def _build_suggestions(self, pwd: str, checks: dict) -> str:
        """Return a human-friendly suggestions string based on checks."""
        missing = [k for k, v in checks.items() if not v]
        lines = []
        if not pwd:
            lines.append("Please enter a password to analyze.")
            return "\n".join(lines)

        if 'length' in missing:
            lines.append("- Use at least 8 characters (longer is better).")
        if 'upper' in missing:
            lines.append("- Add uppercase letters (A-Z).")
        if 'lower' in missing:
            lines.append("- Add lowercase letters (a-z).")
        if 'digit' in missing:
            lines.append("- Include numbers (0-9).")
        if 'special' in missing:
            lines.append("- Include special characters (e.g. !@#$%&*).")

        if not lines:
            lines.append("Good job! This password meets all basic checks. Consider using a longer passphrase for extra security.")

        return "\n".join(lines)

    def _write_suggestions(self, text: str):
        """Display suggestions in the suggestions text widget."""
        self.suggestions.config(state=tk.NORMAL)
        self.suggestions.delete(1.0, tk.END)
        self.suggestions.insert(tk.END, text)
        self.suggestions.config(state=tk.DISABLED)

    def _check_reuse(self, pwd: str) -> bool:
        """Return True if password is in history file (prevents reuse)."""
        if not pwd:
            return False
        try:
            if not os.path.exists(self.history_file):
                return False
            with open(self.history_file, 'r', encoding='utf-8') as f:
                for line in f:
                    if line.rstrip('\n') == pwd:
                        return True
        except Exception:
            # If file read fails, ignore reuse check but report no exception to user
            return False
        return False

    def _append_history(self, pwd: str):
        """Append the analyzed password to the history file (one per line)."""
        if not pwd:
            return
        try:
            # Ensure directory exists
            dirpath = os.path.dirname(self.history_file)
            if dirpath and not os.path.exists(dirpath):
                os.makedirs(dirpath, exist_ok=True)
            with open(self.history_file, 'a', encoding='utf-8') as f:
                f.write(pwd + '\n')
        except Exception:
            # If unable to write history, do not crash the app
            pass

    def generate_password(self):
        """Generate a secure password and place it in the input field."""
        try:
            pwd = self._generate_strong_password(14)
            self.password_var.set(pwd)
            # Auto-analyze generated password
            self.analyze_password()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to generate password: {e}")

    def _generate_strong_password(self, length: int = 14) -> str:
        """Generate a secure password ensuring character class coverage."""
        if length < 8:
            length = 8

        alphabet = string.ascii_letters + string.digits + string.punctuation

        # Ensure at least one char from each required class
        while True:
            # Use secrets for cryptographic randomness
            pwd = ''.join(secrets.choice(alphabet) for _ in range(length))
            checks = self._password_checks(pwd)
            if all(checks.values()):
                return pwd

    def reset(self):
        """Reset UI fields to default state."""
        self.password_var.set("")
        self.strength_var.set("-")
        self.percent_var.set("0%")
        self.progress['value'] = 0
        self._write_suggestions("Use the 'Analyze Password' button to evaluate strength. Suggestions will appear here.\n")

    def confirm_exit(self):
        """Confirm and exit application."""
        if messagebox.askokcancel("Exit", "Are you sure you want to exit?"):
            self.root.destroy()


if __name__ == '__main__':
    try:
        root = tk.Tk()
        app = PasswordStrengthAnalyzer(root)
        root.mainloop()
    except Exception as e:
        messagebox.showerror("Fatal Error", f"An unexpected error occurred: {e}")
