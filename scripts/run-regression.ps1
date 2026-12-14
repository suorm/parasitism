[CmdletBinding()]
param(
    [string] $NetLogoExe = (Join-Path $env:ProgramFiles 'NetLogo 7.0.4\NetLogo_Console.exe'),
    [string] $OutputDirectory,
    [switch] $CompareBaseline
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

function Invoke-BehaviorSpace {
    param(
        [string] $Experiment,
        [int] $ExpectedRuns,
        [string] $ModelPath,
        [string] $SetupFile,
        [string] $TablePath
    )

    & $NetLogoExe --headless --model $ModelPath --setup-file $SetupFile `
        --experiment $Experiment --threads 1 --update-plots --table $TablePath | Out-Host
    if ($LASTEXITCODE -ne 0) {
        throw "NetLogo exited with code $LASTEXITCODE while running $Experiment."
    }

    $lines = @(Get-Content -LiteralPath $TablePath -Encoding UTF8)
    if ($lines.Count -lt 8 -or
        $lines[0] -cne '"BehaviorSpace results (NetLogo 7.0.4)","Table version 2.0"' -or
        -not $lines[6].StartsWith('"[run number]",')) {
        throw "Expected a NetLogo 7.0.4 BehaviorSpace table at $TablePath."
    }

    $rows = $lines | Select-Object -Skip 6 | ConvertFrom-Csv
    $runCount = @($rows.'[run number]' | Sort-Object -Unique).Count
    if ($runCount -ne $ExpectedRuns) {
        throw "Expected $ExpectedRuns runs of $Experiment in $TablePath; found $runCount."
    }

    Write-Host "${Experiment}: $runCount runs, $(@($rows).Count) measurement rows ($TablePath)"
    return $lines
}

function Assert-MatchingTable {
    param([string[]] $Current, [string[]] $Baseline, [string] $Experiment)

    if ($Current.Count -ne $Baseline.Count) {
        throw "$Experiment has $($Current.Count) table lines; expected $($Baseline.Count)."
    }

    for ($index = 0; $index -lt $Current.Count; $index++) {
        # Lines 2 and 4 contain the model path and table generation time.
        if ($index -ne 1 -and $index -ne 3 -and $Current[$index] -cne $Baseline[$index]) {
            $lineNumber = $index + 1
            throw "$Experiment differs from the baseline on table line $lineNumber."
        }
    }
}

$repository = Split-Path -Parent $PSScriptRoot
$NetLogoExe = (Resolve-Path -LiteralPath $NetLogoExe).ProviderPath
if (-not $OutputDirectory) {
    $runId = (Get-Date -Format 'yyyyMMdd-HHmmss') + '-' + [guid]::NewGuid().ToString('N').Substring(0, 8)
    $OutputDirectory = Join-Path $repository "results\runs\regression-$runId"
}
$runDirectory = (New-Item -ItemType Directory -Path $OutputDirectory).FullName

$baselineTag = 'scientific-baseline-v1'
if ($CompareBaseline) {
    $baselineArchive = Join-Path $runDirectory 'baseline.zip'
    $baselineDirectory = Join-Path $runDirectory 'baseline'
    & git -C $repository archive --format=zip "--output=$baselineArchive" $baselineTag
    if ($LASTEXITCODE -ne 0) {
        throw "Could not extract the local tag $baselineTag."
    }
    Expand-Archive -LiteralPath $baselineArchive -DestinationPath $baselineDirectory
}

$expectedRuns = [ordered]@{
    'phase-0-smoke' = 6
    'phase-1-edge-cases' = 4
}
$currentModel = Join-Path $repository 'model\demo.nlogox'
$currentSetup = Join-Path $repository 'tests\regression.xml'
foreach ($experiment in $expectedRuns.Keys) {
    $currentTable = Join-Path $runDirectory "$experiment.csv"
    $current = Invoke-BehaviorSpace $experiment $expectedRuns[$experiment] $currentModel $currentSetup $currentTable

    if ($CompareBaseline) {
        $baselineModel = Join-Path $baselineDirectory 'demo.nlogox'
        $baselineSetup = Join-Path $baselineDirectory 'experiments\regression.xml'
        $baselineTable = Join-Path $runDirectory "$experiment.baseline.csv"
        $baseline = Invoke-BehaviorSpace $experiment $expectedRuns[$experiment] $baselineModel $baselineSetup $baselineTable
        Assert-MatchingTable $current $baseline $experiment
        Write-Host "${experiment}: matches $baselineTag."
    }
}
