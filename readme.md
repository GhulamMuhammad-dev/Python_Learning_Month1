# Python Virtual Environment Setup Guide

## 1. What Is a Virtual Environment?

A Python virtual environment (`venv`) is an isolated Python environment created specifically for a project.

It allows each project to manage its own Python packages and dependencies independently without affecting other projects or the global Python installation.

### Why Do We Need a Virtual Environment?

Imagine working on three different projects:

| Project | Required Package |
|---|---|
| Project A | Django 4.2 |
| Project B | Django 5.2 |
| Project C | Django 5.0 |

Installing different package versions globally can cause dependency conflicts.

A virtual environment solves this problem by giving each project its own independent environment.

### Main Benefits

1. **Dependency Isolation:** Each project manages its own packages.
2. **Version Management:** Different projects can use different versions of the same library.
3. **Clean Global Python:** Avoid cluttering your system-wide Python installation.
4. **Reproducibility:** Share dependencies through a `requirements.txt` file.
5. **Easy Maintenance:** Delete and recreate an environment without affecting other projects.

---

## 2. Create a Virtual Environment

### Step 1: Open the Terminal

In Visual Studio Code:

1. Open your Python project.
2. Navigate to **Terminal → New Terminal**.
3. Make sure the terminal is inside your project directory.

Example:

```powershell
PS C:\Projects\MyPythonProject>
```

### Step 2: Check Python Installation

Execute:

```powershell
python --version
```

Expected output:

```text
Python 3.13.2
```

If the `python` command doesn't work, try:

```powershell
py --version
```

### Step 3: Create the Virtual Environment

Execute:

```powershell
python -m venv .venv
```

**Command explanation:**

- `python`: Runs Python.
- `-m`: Executes a Python module.
- `venv`: Python's built-in virtual environment module.
- `.venv`: Name of the environment directory.

The project structure will look like this:

```text
MyPythonProject/
│
├── .venv/
│
└── main.py
```

---

## 3. Activate the Virtual Environment

Since we are using Windows PowerShell, execute:

```powershell
.venv\Scripts\Activate.ps1
```

After successful activation, the terminal should look like:

```powershell
(.venv) PS C:\Projects\MyPythonProject>
```

The `(.venv)` prefix indicates that the virtual environment is active.

### Fix PowerShell Execution Policy Error

If PowerShell blocks activation, execute:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then activate the environment again:

```powershell
.venv\Scripts\Activate.ps1
```

This changes the execution policy only for the current PowerShell session.

---

## 4. Configure VS Code Python Interpreter

VS Code should use the Python interpreter inside your virtual environment.

Follow these steps:

1. Press `Ctrl + Shift + P`.
2. Search for `Python: Select Interpreter`.
3. Select the interpreter inside your `.venv` directory.

Expected interpreter path:

```text
.venv\Scripts\python.exe
```

This ensures VS Code runs your project using its isolated Python environment.

---

## 5. Install Python Packages

Make sure your virtual environment is activated before installing packages.

### Install a Single Package

```powershell
pip install numpy
```

### Install Multiple Packages

```powershell
pip install numpy pandas matplotlib requests
```

These packages will be installed inside `.venv`, not your global Python environment.

### Check Installed Packages

```powershell
pip list
```

---

## 6. Manage Project Dependencies

Once you have installed your required packages, save their versions in a `requirements.txt` file.

Execute:

```powershell
pip freeze > requirements.txt
```

Your project structure will now look like:

```text
MyPythonProject/
│
├── .venv/
│
├── main.py
│
└── requirements.txt
```

### Reinstall Dependencies

If another developer wants to run your project, they can recreate the dependencies using:

```powershell
pip install -r requirements.txt
```

This installs the package versions recorded in `requirements.txt`.

---

## 7. Deactivate the Virtual Environment

When you finish working on your project, execute:

```powershell
deactivate
```

To activate the environment again when returning to your project:

```powershell
.venv\Scripts\Activate.ps1
```

**Important:** You don't need to recreate the virtual environment every time you work on your project.

---

## 8. Configure .gitignore

You should never commit your virtual environment directory to Git.

Create a `.gitignore` file in your project root directory.

Add the following:

```gitignore
# Virtual environment
.venv/

# Python cache
__pycache__/
*.py[cod]

# Environment variables
.env

# IDE settings
.vscode/
```

This prevents unnecessary files from being committed to your Git repository.

---

## 9. Recommended Python Project Structure

A basic Python project should follow this structure:

```text
MyPythonProject/
│
├── .venv/                  # Virtual environment
│
├── src/                    # Source code (optional)
│
├── main.py                 # Main Python file
│
├── requirements.txt        # Project dependencies
│
├── .gitignore              # Git ignored files
│
└── README.md               # Project documentation
```

---

## 10. Quick Reference: Essential Commands

| Task | Command |
|---|---|
| Check Python version | `python --version` |
| Create environment | `python -m venv .venv` |
| Activate environment | `.venv\Scripts\Activate.ps1` |
| Install package | `pip install package_name` |
| Install dependencies | `pip install -r requirements.txt` |
| List packages | `pip list` |
| Save dependencies | `pip freeze > requirements.txt` |
| Deactivate environment | `deactivate` |

---

## Final Notes

Follow these practices for every new Python project:

- Always create a separate virtual environment.
- Use `.venv` as your environment directory name.
- Activate the environment before installing packages.
- Use `requirements.txt` to manage dependencies.
- Configure VS Code to use the project's virtual environment.
- Add `.venv/` to `.gitignore`.
- Never commit your virtual environment to Git.

**Remember:** A virtual environment keeps your Python projects isolated, organized, and easier to maintain.