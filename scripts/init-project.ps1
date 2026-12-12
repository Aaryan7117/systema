param(
    [Parameter(Mandatory = $true)]
    [string]$Target,

    [ValidateSet("qiq", "ww", "joint")]
    [string]$Company = "joint",

    [switch]$WithSupabase,
    [switch]$NoSculta,
    [switch]$LinkSkills
)

$ErrorActionPreference = "Stop"
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$argsList = @("--target", $Target, "--company", $Company)
if ($WithSupabase) { $argsList += "--with-supabase" }
if ($NoSculta) { $argsList += "--no-sculta" }
if ($LinkSkills) { $argsList += "--link-skills" }

python "$scriptDir\init-project.py" @argsList
exit $LASTEXITCODE
