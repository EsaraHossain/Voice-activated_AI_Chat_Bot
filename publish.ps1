# Simple script to initialize git repo and push to GitHub (Windows PowerShell)
# Usage: run this file from the project root in PowerShell: .\publish.ps1 -RepoName "chatbot" -RemoteUrl "https://github.com/<user>/<repo>.git" -CreateRemote

param(
    [string]$RepoName = "chatbot",
    [string]$RemoteUrl = "",
    [switch]$CreateRemote
n)

# Check for git
if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    Write-Host "git is not installed or not in PATH. Please install Git: https://git-scm.com/" -ForegroundColor Yellow
    return
}

# Init repo if necessary
if (-not (git rev-parse --is-inside-work-tree 2>$null)) {
    git init
    git add .
    git commit -m "Initial commit"
    Write-Host "Local repo initialized and committed." -ForegroundColor Green
} else {
    Write-Host "Repository already initialized locally." -ForegroundColor Cyan
}

# If user wants to create a GitHub repo automatically and GitHub CLI is available
if ($CreateRemote) {
    if (Get-Command gh -ErrorAction SilentlyContinue) {
        Write-Host "Using GitHub CLI to create the repo..." -ForegroundColor Green
        gh repo create $RepoName --public --source . --remote origin --push
        return
    } else {
        Write-Host "GitHub CLI not found. Please create a repository manually or install `gh` from https://cli.github.com/" -ForegroundColor Yellow
    }
}

# If RemoteUrl provided, add remote and push
if ($RemoteUrl) {
    git remote add origin $RemoteUrl
    git branch -M main
    git push -u origin main
    Write-Host "Pushed to $RemoteUrl" -ForegroundColor Green
} else {
    Write-Host "No remote provided. Create a repo at GitHub.com or use GitHub CLI. To push manually, set a remote and push:" -ForegroundColor Cyan
    Write-Host "  git remote add origin https://github.com/<user>/$RepoName.git" -ForegroundColor Cyan
    Write-Host "  git branch -M main" -ForegroundColor Cyan
    Write-Host "  git push -u origin main" -ForegroundColor Cyan
}
