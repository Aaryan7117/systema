param(
    [switch]$Refresh,
    [switch]$Clean
)

$ErrorActionPreference = "Stop"
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$argsList = @()
if ($Refresh) { $argsList += "--refresh" }
if ($Clean) { $argsList += "--clean" }

python "$scriptDir\install-skills.py" @argsList
exit $LASTEXITCODE
