[CmdletBinding()]
param(
    [switch]$Clean,
    [switch]$RunTest,
    [ValidateSet("Debug", "Release")]
    [string]$Configuration = "Release"
)

$ErrorActionPreference = "Stop"
Set-Location -LiteralPath $PSScriptRoot

if ($Clean) {
    Remove-Item -LiteralPath "build" -Recurse -Force -ErrorAction SilentlyContinue
    Get-ChildItem -Path "python/neural_network" -Filter "_native*" -File -ErrorAction SilentlyContinue |
        Remove-Item -Force
    Remove-Item -LiteralPath "python/neural_network/libwinpthread-1.dll" -Force -ErrorAction SilentlyContinue
}

$pythonCommand = Get-Command python -ErrorAction SilentlyContinue
if (-not $pythonCommand) {
    $pythonCommand = Get-Command python3 -ErrorAction SilentlyContinue
}
if (-not $pythonCommand) {
    throw "Python was not found on PATH."
}
if (-not (Get-Command cmake -ErrorAction SilentlyContinue)) {
    throw "CMake was not found on PATH."
}

$python = $pythonCommand.Source
& $python -m pybind11 --cmakedir *> $null
if ($LASTEXITCODE -ne 0) {
    throw "pybind11 is not installed. Run: python -m pip install pybind11"
}

cmake -S $PSScriptRoot -B (Join-Path $PSScriptRoot "build") `
    -DPython3_EXECUTABLE="$python"
if ($LASTEXITCODE -ne 0) {
    throw "CMake configuration failed."
}

cmake --build (Join-Path $PSScriptRoot "build") --config $Configuration
if ($LASTEXITCODE -ne 0) {
    throw "C++ build failed."
}

$module = Get-ChildItem -Path "python/neural_network" -Filter "_native*" -File -ErrorAction SilentlyContinue |
    Select-Object -First 1

if (-not $module) {
    throw "Built Python module was not found."
}

Write-Host "Built module: $($module.FullName)" -ForegroundColor Green

if ($RunTest) {
    $previousPythonPath = $env:PYTHONPATH
    $env:PYTHONPATH = Join-Path $PSScriptRoot "python"
    & $python -c "from neural_network import NNConfig, Model; cfg=NNConfig(input_size=3, hidden_size=4, num_hidden_layers=1, output_size=2); print(Model(cfg).forward([[1.0, 2.0, 3.0]]))"
    $testExitCode = $LASTEXITCODE
    $env:PYTHONPATH = $previousPythonPath
    if ($testExitCode -ne 0) {
        throw "Python module test failed."
    }
}
