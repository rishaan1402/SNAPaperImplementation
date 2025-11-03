# GitHub Setup Guide

This guide will help you push your project to GitHub.

## Prerequisites

1. GitHub account (create one at https://github.com if you don't have it)
2. Git installed on your system
3. GitHub CLI or SSH keys configured (optional but recommended)

## Step-by-Step Instructions

### 1. Initialize Git Repository

Run these commands in your project directory:

```bash
# Initialize git repository
git init

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit: CNCG Influence Maximization project"
```

### 2. Create GitHub Repository

**Option A: Using GitHub Web Interface**
1. Go to https://github.com/new
2. Repository name: `influence-maximization-cncg` (or any name you prefer)
3. Description: "Influence Maximization in Social Networks using CNCG Algorithm"
4. Set to Public or Private
5. **DO NOT** initialize with README, .gitignore, or license (we already have these)
6. Click "Create repository"

**Option B: Using GitHub CLI**
```bash
gh repo create influence-maximization-cncg --public --source=. --remote=origin --push
```

### 3. Connect and Push to GitHub

If you used Option A (Web Interface), run:

```bash
# Add remote repository (replace YOUR_USERNAME and REPO_NAME)
git remote add origin https://github.com/YOUR_USERNAME/REPO_NAME.git

# Push to GitHub
git branch -M main
git push -u origin main
```

If you have SSH configured, use:
```bash
git remote add origin git@github.com:YOUR_USERNAME/REPO_NAME.git
git branch -M main
git push -u origin main
```

### 4. Verify

1. Go to your repository on GitHub
2. Verify all files are uploaded
3. Check that README.md displays correctly

## File Structure on GitHub

Your repository should contain:
```
├── .gitignore
├── LICENSE
├── README.md
├── README_Project_Files.md
├── GITHUB_SETUP.md (this file)
├── Mini_Project_Report.md
├── cncg_algorithm_demo.py
├── visualize_toy_network.py
├── requirements.txt
└── toy_network.csv
```

## Additional GitHub Features

### Add Repository Topics

On GitHub, go to your repository → Settings → Topics, and add:
- `influence-maximization`
- `social-networks`
- `graph-algorithms`
- `python`
- `community-detection`

### Enable GitHub Pages (Optional)

If you want to host the report:
1. Go to Settings → Pages
2. Source: Deploy from a branch
3. Branch: main, folder: / (root)
4. Save

## Troubleshooting

### Authentication Issues

If you get authentication errors:
1. Use Personal Access Token (PAT) instead of password
2. Generate token at: https://github.com/settings/tokens
3. Use token as password when pushing

### Push Rejected

If push is rejected:
```bash
git pull origin main --allow-unrelated-histories
git push -u origin main
```

## Next Steps

After pushing:
1. ✅ Star your own repository
2. ✅ Add a description and topics
3. ✅ Create issues for future enhancements
4. ✅ Share with collaborators

---

**Need Help?** Open an issue on GitHub or check Git documentation.

