# Installs/updates this skill into Claude Code's skills directory.
#
# Usage:
#   .\install-claude-code.ps1                 # installs for the current user (all projects)
#   .\install-claude-code.ps1 -Scope project   # installs into .claude/skills of a specific project
#   .\install-claude-code.ps1 -Scope project -ProjectPath "E:\path\to\project"

param(
    [ValidateSet("user", "project")]
    [string]$Scope = "user",
    [string]$ProjectPath = (Get-Location).Path
)

$SkillName = "sri-lanka-personal-data-protection"
$SourceDir = Split-Path -Parent $PSScriptRoot

if ($Scope -eq "user") {
    $TargetRoot = Join-Path $HOME ".claude\skills"
} else {
    $TargetRoot = Join-Path $ProjectPath ".claude\skills"
}

$TargetDir = Join-Path $TargetRoot $SkillName

New-Item -ItemType Directory -Force -Path $TargetRoot | Out-Null

if (Test-Path $TargetDir) {
    Write-Host "Removing existing install at $TargetDir"
    Remove-Item -Recurse -Force -Confirm:$false $TargetDir
}

Write-Host "Copying skill from $SourceDir to $TargetDir"
Copy-Item -Recurse -Path $SourceDir -Destination $TargetDir

# Don't ship the install/ tooling or VCS metadata inside the installed skill copy.
Remove-Item -Recurse -Force -Confirm:$false (Join-Path $TargetDir "install") -ErrorAction SilentlyContinue
Remove-Item -Recurse -Force -Confirm:$false (Join-Path $TargetDir ".git") -ErrorAction SilentlyContinue

Write-Host "Installed '$SkillName' skill ($Scope scope) at $TargetDir"
Write-Host "Restart Claude Code (or start a new session) to pick it up."
