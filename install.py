import os
import shutil
import sys
import stat

def install_hook(target_repo):
    target_repo = os.path.abspath(target_repo)
    
    # Check if target is a git repo
    hooks_dir = os.path.join(target_repo, '.git', 'hooks')
    if not os.path.isdir(hooks_dir):
        print(f"Error: '{target_repo}' does not appear to be a valid git repository (no .git/hooks directory found).")
        return False

    print(f"Installing git-secrets-hook into: {target_repo}")

    # Source files (assumes running from the git-secrets-hook project root)
    source_dir = os.path.dirname(os.path.abspath(__file__))
    files_to_copy = {
        'scanner.py': 'scanner.py',
        'patterns.json': 'patterns.json',
        'hook_template.sh': 'pre-commit'
    }

    modified = False

    try:
        for src_name, dest_name in files_to_copy.items():
            src_path = os.path.join(source_dir, src_name)
            dest_path = os.path.join(hooks_dir, dest_name)

            if not os.path.exists(src_path):
                print(f"Error: Source file '{src_name}' not found in {source_dir}.")
                return False
            
            # Check if pre-commit already exists
            if dest_name == 'pre-commit' and os.path.exists(dest_path):
                # Simple check to see if it's already our hook
                with open(dest_path, 'r') as f:
                    content = f.read()
                if "scanner.py" in content and "HOOK_DIR" in content:
                    print("  - pre-commit hook already detected, updating/overwriting...")
                else:
                    print("  - WARNING: Existing pre-commit hook found!")
                    print("    Please manually append the logic from 'hook_template.sh' to your existing hook.")
                    print("    Skipping overwrite of pre-commit.")
                    # Only copy the scanner files
                    continue

            shutil.copy2(src_path, dest_path)
            print(f"  - Copied {src_name} -> .git/hooks/{dest_name}")
            modified = True

            # Make pre-commit executable
            if dest_name == 'pre-commit':
                st = os.stat(dest_path)
                os.chmod(dest_path, st.st_mode | stat.S_IEXEC)
                print("  - Made pre-commit executable")

        if modified:
            print("\nSuccess! The secret scanner is now installed.")
        else:
            print("\nInstallation skipped (or partial/manual required).")

        return True

    except Exception as e:
        print(f"An error occurred: {e}")
        return False

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python install.py <path_to_target_repo>")
        print("Example: python install.py ../my-other-project")
        sys.exit(1)
    
    install_hook(sys.argv[1])
