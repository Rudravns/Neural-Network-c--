[CmdletBinding()]
param(
    [switch]$Clean,
    [switch]$RunTest
)

$ErrorActionPreference = "Stop"
Set-Location -LiteralPath $PSScriptRoot

if ($Clean) {
    Remove-Item -LiteralPath "build" -Recurse -Force -ErrorAction SilentlyContinue
}

$python = (Get-Command python).Source
cmake -S . -B build -G "MinGW Makefiles" `
    -DPython3_EXECUTABLE="$python"
cmake --build build --config Release

$module = Get-ChildItem -Path "build" -Filter "neural_network_cpp*.pyd" -Recurse -File |
    Select-Object -First 1

if (-not $module) {
    throw "Built Python module was not found."
}

Copy-Item -LiteralPath $module.FullName -Destination "neural_network_cpp.pyd" -Force
Write-Host "Built module: $((Resolve-Path 'neural_network_cpp.pyd').Path)" -ForegroundColor Green

if ($RunTest) {
    python -c "import neural_network_cpp as nn; cfg=nn.NNConfig(); cfg.input_size=3; cfg.hidden_size=4; cfg.num_hidden_layers=1; cfg.output_size=2; model=nn.Model(cfg); print(model.forward([[1.0, 2.0, 3.0]]))"
}
