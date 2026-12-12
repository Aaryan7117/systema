param(
    [Parameter(Mandatory = $true)]
    [string]$Target,

    [switch]$WithGoogleWorkspace,
    [switch]$LinkSkills
)

$ErrorActionPreference = "Stop"
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$argsList = @("--target", $Target)
if ($WithGoogleWorkspace) { $argsList += "--with-google-workspace" }
if ($LinkSkills) { $argsList += "--link-skills" }

python "$scriptDir\init-ops-workspace.py" @argsList
exit $LASTEXITCODE
