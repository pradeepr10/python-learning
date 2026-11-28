# Lesson 01 – Python Development Environment, Virtual Environments and Git/GitHub

## 1. Python development environment

A Python development environment contains the tools required to write, execute, test and manage Python programs.

Our setup:
- Operating System: macOS
- Programming Language: Python 3.13
- IDE: Visual Studio Code
- Version Control: Git
- Remote Repository: GitHub

### Verify Python installation

```bash
python3 --version
which python3
python3 -m pip --version
```

- `python3 --version`: Displays the installed Python version.
- `which python3`: Shows the Python executable location.
- `python3 -m pip --version`: Checks whether pip is installed.

## 2. Python project structure

Our project structure:

```text
python-learning/
├── .venv/
├── .gitignore
├── week-01-python-basics/
│   ├── examples/
│   ├── exercises/
│   ├── mini-projects/
│   └── notes/
└── Data Engineering Roadmap.pdf
```

## 3. What is pip?

**pip** is Python's package installer. It allows us to install and manage external Python libraries.

PyPI (Python Package Index) is the repository where many Python packages are published.

Example:

```bash
python -m pip install requests
```

Verify installation:

```bash
python -m pip show requests
```

Example of using the Requests library:

```python
import requests

response = requests.get("https://www.google.com")

print("Status Code:", response.status_code)
print("Website URL:", response.url)
```

## 4. What is a virtual environment?

A virtual environment is an isolated Python environment for a particular project.

It helps:
- Maintain separate dependencies for different projects.
- Avoid package version conflicts.
- Keep project dependencies independent.
- Make projects easier to reproduce.

For example:

Project A may require pandas version 2.x, while Project B may require a different version.

Virtual environments allow both projects to maintain their own dependencies.

### Create a virtual environment

From the project root:

```bash
python3 -m venv .venv
```

Explanation:
- `python3`: Uses the installed Python interpreter.
- `-m venv`: Runs Python's built-in virtual environment module.
- `.venv`: Name of the environment directory.

### Activate the environment on macOS

```bash
source .venv/bin/activate
```

After activation, the terminal usually displays:

```text
(.venv)
```

### Verify the environment

```bash
which python
python --version
python -m pip --version
```

The Python executable should point to the project's `.venv` directory.

### Install packages inside the environment

```bash
python -m pip install requests
```

### Deactivate the environment

```bash
deactivate
```

This exits the virtual environment. It does not delete it.

## 5. What is Git?

Git is a distributed version control system.

It tracks changes in files and allows developers to maintain a history of their code.

Important Git concepts:

| Concept | Meaning |
|---|---|
| Repository | Project managed by Git |
| Working directory | Files where you make changes |
| Staging area | Changes selected for the next commit |
| Commit | Saved snapshot of staged changes |
| Branch | Separate line of development |
| Remote | Repository hosted elsewhere |

## 6. What is GitHub?

GitHub is an online platform for hosting Git repositories.

Git and GitHub are different:

- Git manages version history locally.
- GitHub hosts repositories online and supports collaboration.

Common uses:
- Backup code online.
- Share projects.
- Collaborate with other developers.
- Track issues and changes.
- Maintain a portfolio.

## 7. Initialize Git in a project

Navigate to the project:

```bash
cd ~/Documents/python-learning
```

Initialize Git:

```bash
git init
```

Check repository status:

```bash
git status
```

## 8. What is .gitignore?

`.gitignore` tells Git which untracked files and directories should be ignored.

For our Python project, the root `.gitignore` contains:

```gitignore
# Python virtual environment
.venv/

# Python cache files
__pycache__/
*.py[cod]

# Environment variables and secrets
.env

# macOS files
.DS_Store

# Jupyter checkpoints
.ipynb_checkpoints/
```

Why ignore `.venv`?

Virtual environments contain installed packages, executables and other environment-specific files. They should generally not be uploaded to GitHub.

## 9. Git staging area

Staging means selecting which changes should be included in the next commit.

### Stage all eligible changes

```bash
git add .
```

### Stage one particular file

```bash
git add week-01-python-basics/examples/hello_world.py
```

### Stage multiple files

```bash
git add file1.py file2.py
```

### Stage a complete folder

```bash
git add week-01-python-basics/examples/
```

### Stage all changes in the repository

```bash
git add -A
```

### Check staged changes

```bash
git status
```

Important: `git add` does not upload files to GitHub. It only stages them locally.

## 10. Commit changes

A commit saves a snapshot of the staged changes in the local Git repository.

```bash
git commit -m "Initial commit: Python learning setup"
```

View commit history:

```bash
git log --oneline
```

## 11. Connect local Git repository to GitHub

Add the remote repository:

```bash
git remote add origin https://github.com/USERNAME/python-learning.git
```

Verify the remote:

```bash
git remote -v
```

`origin` is the conventional name given to the main remote repository.

## 12. Push changes to GitHub

```bash
git push -u origin main
```

- `git push`: Uploads local commits to the remote repository.
- `-u`: Sets the upstream tracking relationship.
- `origin`: Remote repository name.
- `main`: Branch being pushed.

For subsequent pushes, you can generally use:

```bash
git push
```

## 13. Everyday Git workflow

Use this sequence whenever you update your learning repository:

```bash
git status

git add filename.py

git commit -m "Add Python example"

git push
```

Remember:

| Command | Purpose |
|---|---|
| `git status` | Check repository changes |
| `git add` | Stage changes |
| `git commit` | Save changes locally |
| `git push` | Upload commits to GitHub |
| `git log --oneline` | View commit history |
| `git remote -v` | View remote repositories |

## 14. Important learning points

1. Python virtual environments isolate project dependencies.
2. pip installs Python packages.
3. PyPI hosts Python packages.
4. Git tracks changes and maintains version history.
5. GitHub hosts Git repositories online.
6. Staging selects changes for a commit.
7. Commits save changes locally.
8. Push uploads commits to GitHub.
9. `.gitignore` prevents unwanted files from being tracked.

## 15. Practice exercises

1. Create a new Python virtual environment.
2. Activate and deactivate it.
3. Install the Requests package.
4. Create a Python file and execute it.
5. Create a new file in the examples folder.
6. Stage only that file using `git add`.
7. Check the staging area using `git status`.
8. Commit and push your changes to GitHub.

**Lesson outcome:** You can create a Python development environment, manage project dependencies and publish your Python work using Git and GitHub.