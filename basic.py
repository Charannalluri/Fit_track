import os
import subprocess

# Replace this with your actual roll number
roll_number = "12345"
project_dir = f"fittrack-project-{roll_number}"
github_user = "YOUR_GITHUB_USERNAME"

def run_command(command):
    """Helper to execute shell commands and print output"""
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"Error: {result.stderr}")
    return result.stdout

# --- Task 1: Project Setup ---
path = os.path.join(os.path.expanduser("~"), "Desktop", project_dir)
os.makedirs(path, exist_ok=True)
os.chdir(path)

content = "Project: FitTrack Mobile App\nTeam: Development Team Alpha\nStart Date: January 2026"
with open("project-info.txt", "w") as f:
    f.write(content)

# --- Task 2: Git Initialization ---
run_command("git init")
run_command(f'git config user.name "DevStudent{roll_number}"')
run_command(f'git config user.email "student{roll_number}@university.edu"')

# --- Task 3: Initial Commit ---
run_command("git add project-info.txt")
run_command('git commit -m "feat: initialize FitTrack project"')

# --- Task 4: Feature Addition ---
with open("project-info.txt", "a") as f:
    f.write("\nFeatures:\n- User authentication\n- Workout tracking")
run_command("git add project-info.txt")
run_command('git commit -m "feat: add features list"')

# --- Task 5: Bug Fix ---
with open("project-info.txt", "r") as f:
    data = f.read()
data = data.replace("January 2026", "February 2026")
with open("project-info.txt", "w") as f:
    f.write(data)

run_command("git add project-info.txt")
run_command('git commit -m "fix: correct start date"')

# --- Final Submission Outputs ---
print("\n--- SUBMISSION REQUIREMENTS ---\n")
print(f"1. Final project-info.txt:\n{open('project-info.txt').read()}\n")
print(f"2. Git Log:\n{run_command('git log --oneline')}")
print(f"3. Git Remote:\n{run_command('git remote -v')}")