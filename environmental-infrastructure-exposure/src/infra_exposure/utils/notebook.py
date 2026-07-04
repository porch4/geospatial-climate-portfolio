from pathlib import Path


def find_project_root():
    """Find the project root by looking for the 
    pyproject.toml and README.md files."""

    project_root = Path.cwd()
    
    while not ((project_root / "pyproject.toml").exists() and (project_root / "README.md").exists()):
        if project_root.parent == project_root:
            raise FileNotFoundError("Project root not found")
        project_root = project_root.parent
        
    return project_root