# Python Project

A simple Python application starter template.

## Prerequisites

- Python 3.8+ installed on your system
- pip (Python package installer)

## Setup Instructions (Windows PowerShell)

1. **Navigate to the project directory:**
   ```powershell
   cd 'C:\Users\g.greda\Documents\VisualStudioCode\Gina'
   ```

2. **Create a virtual environment (recommended):**
   ```powershell
   python -m venv .venv
   ```

3. **Activate the virtual environment:**
   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

4. **Install dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```

5. **Run the application:**
   ```powershell
   python main.py
   ```

## Development

- **Add new dependencies:** Edit `requirements.txt` and run `pip install -r requirements.txt`
- **Deactivate virtual environment:** Run `deactivate` in PowerShell
- **Check Python version:** `python --version`
- **Upgrade pip:** `python -m pip install --upgrade pip`

## Project Structure

```
Gina/
├── main.py              # Main application entry point
├── requirements.txt     # Python dependencies
├── README.md           # This file
└── .gitignore          # Git ignore rules
```

## 🧪 Testing

This project includes a comprehensive test suite using pytest.

### Running Tests

```powershell
# Run all tests
python -m pytest

# Run tests with verbose output
python -m pytest -v

# Run specific test file
python -m pytest test_main.py

# Run tests with coverage report
python -m pytest --cov=. --cov-report=term-missing

# Run tests and generate HTML coverage report
python -m pytest --cov=. --cov-report=html

# Run specific test class
python -m pytest test_main.py::TestGreetFunction

# Run specific test method
python -m pytest test_main.py::TestGreetFunction::test_greet_default
```

### Test Structure

- `test_main.py` - Unit and integration tests for main.py
- `pyproject.toml` - Pytest configuration
- Tests cover:
  - ✅ Unit tests for individual functions
  - ✅ Integration tests for full application
  - ✅ Mock testing for external dependencies
  - ✅ Edge cases and error handling
  - ✅ Test fixtures for reusable test data

### Test Coverage

Current test coverage: **97%** (16 tests passing)

- `greet()` function: 100% coverage
- `get_system_info()` function: 100% coverage  
- `main()` function: 94% coverage
- Integration tests: Complete

### Adding New Tests

1. Create test functions starting with `test_`
2. Use descriptive test class names like `TestYourFunction`
3. Include docstrings explaining what each test does
4. Use pytest fixtures for reusable test data
5. Mock external dependencies when needed

Example test:
```python
def test_your_function():
    """Test your function with expected input."""
    result = your_function("input")
    assert result == "expected_output"
```

## 🎨 Code Formatting & Quality

This project uses automated code formatting and quality tools to maintain consistent, readable code.

### Quick Formatting

```powershell
# Format all code at once (recommended)
python format_code.py

# Or run tools individually:
python -m isort .          # Sort imports
python -m black .          # Format code 
python -m flake8 main.py test_main.py  # Check style
```

### Formatting Tools

**Black (Code Formatter)**
- Automatically formats Python code to PEP 8 standards
- Uses 88-character line length (slightly longer than PEP 8's 79)
- Handles indentation, spacing, quotes, and line breaks
- Zero configuration - opinionated formatting

```powershell
# Format all Python files
python -m black .

# Check what would be formatted (dry run)
python -m black --check --diff .

# Format specific files
python -m black main.py test_main.py
```

**isort (Import Organizer)**
- Automatically sorts and organizes import statements
- Groups imports: standard library, third party, local
- Removes unused imports and ensures consistent formatting

```powershell
# Sort all imports
python -m isort .

# Check import sorting (dry run)
python -m isort --check-only --diff .
```

**flake8 (Style Checker)**
- Checks code for PEP 8 compliance and potential errors
- Configured to work with Black (88-char line length)
- Detects unused imports, undefined variables, and style issues

```powershell
# Check all Python files
python -m flake8 .

# Check specific files
python -m flake8 main.py test_main.py
```

### Pre-commit Hooks (Optional)

Set up automatic formatting on every commit:

```powershell
# Install pre-commit (already in requirements.txt)
pip install pre-commit

# Install the git hook scripts
pre-commit install

# Run hooks on all files (optional)
pre-commit run --all-files
```

After setup, formatting will run automatically when you commit:
- Code gets formatted with Black
- Imports get sorted with isort  
- Style gets checked with flake8
- Tests run to ensure code still works

### Development Workflow

1. **Write code** in your preferred style
2. **Run formatter** before committing:
   ```powershell
   python format_code.py
   ```
3. **Fix any issues** reported by flake8
4. **Commit your changes** - pre-commit hooks will run automatically
5. **Push to repository** with confidence

### Configuration Files

- `pyproject.toml` - Black, isort, and flake8 settings
- `.pre-commit-config.yaml` - Pre-commit hook configuration
- `format_code.py` - All-in-one formatting script

### VSCode Integration (Recommended)

Add these settings to your VSCode `settings.json`:

```json
{
    "python.formatting.provider": "black",
    "python.linting.enabled": true,
    "python.linting.flake8Enabled": true,
    "python.sortImports.args": ["--profile", "black"],
    "editor.formatOnSave": true,
    "editor.codeActionsOnSave": {
        "source.organizeImports": true
    }
}
```

This will automatically format and organize imports when you save files.

## Next Steps

1. Modify `main.py` to implement your specific functionality
2. Add dependencies to `requirements.txt` as needed
3. ✅ **Testing setup complete** - Run `python -m pytest` to verify
4. Set up linting with flake8 or black for code formatting

## 💡 Common Dependencies to Consider

Uncomment in `requirements.txt` as needed:

**Core Dependencies:**
- `requests` - HTTP client for API calls
- `pandas` - Data manipulation and analysis
- `numpy` - Numerical computing
- `flask` / `fastapi` - Web frameworks

**Testing Dependencies (already included):**
- ✅ `pytest` - Testing framework
- ✅ `pytest-cov` - Coverage reporting
- ✅ `pytest-mock` - Mocking utilities

**Code Formatting & Quality (already included):**
- ✅ `black` - Code formatter (88-char line length)
- ✅ `isort` - Import statement organizer  
- ✅ `flake8` - Code linting and style checking
- ✅ `pre-commit` - Git hooks for automatic formatting

**Development Dependencies:**
- `mypy` - Static type checking

## Troubleshooting

- **PowerShell execution policy error:** Run `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`
- **Python not found:** Ensure Python is installed and added to PATH
- **Virtual environment activation fails:** Try `Set-ExecutionPolicy Unrestricted` (run as administrator)