# Git Secrets Scanner Hook

A simple but effective pre-commit hook to prevent you from accidentally committing sensitive information like API keys, private keys, and tokens.

## What it detects
- AWS Access Key IDs & Secret Keys
- Google Cloud API Keys
- OpenAI API Keys
- Stripe API Keys
- GitHub Personal Access Tokens
- RSA/SSH Private Keys

## Easy Installation

You can easily install this hook into any of your projects using the included `install.py` script.

1.  **Open your terminal** in this `git-secrets-hook` directory.
2.  **Run the installer** pointing to your target project:

    ```bash
    python install.py ../your-other-project-path
    ```

    *For example:*
    ```bash
    python install.py "C:\Users\Username\Documents\MyProject"
    ```

This script will:
*   Copy the scanner and patterns files into the `.git/hooks/` folder of the target repo.
*   Create or update the `pre-commit` hook to run the scanner.
*   Make the hook executable.

**Note:** If the target project already has a pre-commit hook, the script will **not** overwrite it. It will copy the scanner files but ask you to manually add the launch command to your existing `pre-commit` file.

## Manual Installation

If you prefer to install manually:

1.  Copy `scanner.py` and `patterns.json` to `.git/hooks/` in your target repo.
2.  Copy `hook_template.sh` to `.git/hooks/pre-commit` in your target repo.
3.  Ensure `pre-commit` is executable (`chmod +x .git/hooks/pre-commit`).

## Usage

Just use `git commit` as normal! 

- The hook runs automatically before every commit.
- It scans only the files you have staged (`git add`).
- If a secret is found, the commit is **blocked**, and you will see a red warning message.
- If no secrets are found, the commit proceeds.

## Customization

You can add your own regex patterns by editing `patterns.json`.
