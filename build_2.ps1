# Clear screen     
Clear-Host

# Compile the entry point and its implementations
g++ -std=c++20 -Iinclude/MATH -Iinclude/Model `
    src/main.cpp `
    src/MATH/matrix.cpp `
    src/Model/model.cpp `
    -I"C:/Users/kumar1272/raylib-6.0_win64_mingw-w64/raylib-6.0_win64_mingw-w64/include" `
    -L"C:/Users/kumar1272/raylib-6.0_win64_mingw-w64/raylib-6.0_win64_mingw-w64/lib" `
    -lraylib -lopengl32 -lgdi32 -lwinmm `
    -o NN.exe

# Run if compilation succeeds
if ($LASTEXITCODE -eq 0) {
    Write-Host "Compilation successful! Running NN.exe..." -ForegroundColor Green
    .\NN.exe
} else {
    Write-Host "Compilation failed." -ForegroundColor Red
}
