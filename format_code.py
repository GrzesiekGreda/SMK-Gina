#!/usr/bin/env python3
"""
Code formatting script for development workflow.
Run this to format all Python files in the project.
"""

import subprocess
import sys
from pathlib import Path


def run_command(command: list[str], description: str) -> bool:
    """Run a command and return True if successful."""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        if result.stdout:
            print(result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed:")
        print(e.stderr if e.stderr else e.stdout)
        return False


def main():
    """Main formatting workflow."""
    print("🎨 Python Code Formatting Workflow")
    print("=" * 50)

    # Get the project root directory
    project_root = Path(__file__).parent

    # Change to project directory
    import os

    os.chdir(project_root)

    # Define formatting commands
    commands = [
        (["python", "-m", "isort", "."], "Sorting imports with isort"),
        (["python", "-m", "black", "."], "Formatting code with Black"),
        (
            [
                "python",
                "-m",
                "flake8",
                "--max-line-length=88",
                "--extend-ignore=E203,W503",
                "main.py",
                "test_main.py",
                "format_code.py",
            ],
            "Checking code style with flake8",
        ),
        (["python", "-m", "pytest", "-v"], "Running tests to ensure code still works"),
    ]

    success_count = 0
    for command, description in commands:
        if run_command(command, description):
            success_count += 1
        else:
            print(f"\n⚠️  Formatting step failed: {description}")
            break
        print()

    print("=" * 50)
    if success_count == len(commands):
        print("🎉 All formatting steps completed successfully!")
        print("✨ Your code is now properly formatted and tested!")
    else:
        print(f"⚠️  {success_count}/{len(commands)} steps completed.")
        print("Please fix the issues above before committing.")
        sys.exit(1)


if __name__ == "__main__":
    main()
