# Clear screen     
Clear-Host

# Compile all source files across subdirectories
g++ -std=c++20 `
    src/main.cpp `
    -o NN.exe `


# Run if compilation succeeds
if ($LASTEXITCODE -eq 0) {
    Write-Host "Compilation successful! Running NN.exe..." -ForegroundColor Green
    .\NN.exe
} else {
    Write-Host "Compilation failed." -ForegroundColor Red
}
