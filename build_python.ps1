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
    Remove-Item -LiteralPath "neural_network_cpp.pyd" -Force -ErrorAction SilentlyContinue
    Remove-Item -LiteralPath "neural_network_cpp.so" -Force -ErrorAction SilentlyContinue
    Remove-Item -LiteralPath "neural_network_cpp.dylib" -Force -ErrorAction SilentlyContinue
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

$module = Get-ChildItem -Path "build" -File |
    Where-Object { $_.Name -like "neural_network_cpp*.pyd" -or $_.Name -like "neural_network_cpp*.so" -or $_.Name -like "neural_network_cpp*.dylib" } |
    Select-Object -First 1
if (-not $module) {
    $module = Get-ChildItem -Path "build" -Recurse -File |
        Where-Object { $_.Name -like "neural_network_cpp*.pyd" -or $_.Name -like "neural_network_cpp*.so" -or $_.Name -like "neural_network_cpp*.dylib" } |
        Select-Object -First 1
}

if (-not $module) {
    throw "Built Python module was not found."
}

if ($module.Name -like "*.pyd") {
    $copyName = "neural_network_cpp.pyd"
} elseif ($module.Name -like "*.dylib") {
    $copyName = "neural_network_cpp.dylib"
} else {
    $copyName = "neural_network_cpp.so"
}
$copyTarget = Join-Path $PSScriptRoot $copyName
Copy-Item -LiteralPath $module.FullName -Destination $copyTarget -Force
Write-Host "Built module: $copyTarget" -ForegroundColor Green

if ($RunTest) {
    & $python -c "import neural_network_cpp as nn; cfg=nn.NNConfig(); cfg.input_size=3; cfg.hidden_size=4; cfg.num_hidden_layers=1; cfg.output_size=2; model=nn.Model(cfg); print(model.forward([[1.0, 2.0, 3.0]]))"
}
