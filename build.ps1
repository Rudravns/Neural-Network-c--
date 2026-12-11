# Build and optionally run this C++ project.
[CmdletBinding()]
param(
    [switch]$NoRun,
    [switch]$Clean
)

$ErrorActionPreference = "Stop"

Set-Location -LiteralPath $PSScriptRoot

if ($Clean) {
    Remove-Item -LiteralPath "NN.exe" -Force -ErrorAction SilentlyContinue
    Remove-Item -LiteralPath "NN.pdb" -Force -ErrorAction SilentlyContinue
    Write-Host "Clean complete." -ForegroundColor Green
    exit 0
}

$compiler = Get-Command g++ -ErrorAction SilentlyContinue
if (-not $compiler) {
    Write-Error "g++ was not found on PATH. Install GCC or add g++ to PATH."
    exit 1
}

$sourceFiles = @(
    Get-ChildItem -Path "src" -Filter "*.cpp" -Recurse -File |
        Sort-Object FullName
)

if ($sourceFiles.Count -eq 0) {
    Write-Error "No C++ source files found under src."
    exit 1
}

$includeDirectories = @(
    Get-ChildItem -Path $PSScriptRoot -Include "*.h", "*.hh", "*.hpp", "*.hxx" -File -Recurse |
        ForEach-Object { $_.DirectoryName } |
        Sort-Object -Unique
)

$compilerArguments = @(
    "-std=c++20"
    "-Wall"
    "-Wextra"
    "-Wpedantic"
)

foreach ($directory in $includeDirectories) {
    $compilerArguments += "-I$directory"
}

$compilerArguments += @($sourceFiles | ForEach-Object { $_.FullName })
$compilerArguments += @("-o", "NN.exe")

Write-Host "Building NN.exe..." -ForegroundColor Cyan

& $compiler.Source @compilerArguments

if ($LASTEXITCODE -ne 0) {
    Write-Host "Build failed." -ForegroundColor Red
    exit $LASTEXITCODE
}

Write-Host "Build successful: $((Resolve-Path "NN.exe").Path)" -ForegroundColor Green

if ($NoRun) {
    exit 0
}

Write-Host ""
Write-Host "Running NN.exe..." -ForegroundColor Cyan
& (Join-Path $PSScriptRoot "NN.exe")

$runExitCode = $LASTEXITCODE
if ($runExitCode -ne 0) {
    Write-Host "NN.exe exited with code $runExitCode." -ForegroundColor Yellow
}

exit $runExitCode