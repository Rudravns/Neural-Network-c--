# Neural Network C++

A portable C++20 neural-network core with a Python/pybind11 module.

## Requirements

- C++20 compiler
- CMake 3.20 or newer
- Python 3

## Python setup

Install Python dependencies:

```text
python -m pip install -r requirements.txt
```

Build the module:

Windows PowerShell:

```text
./build_python.ps1 -RunTest
```

Other PowerShell or CMake environments:

```text
cmake -S . -B build -DPython3_EXECUTABLE="$(which python)"
cmake --build build
```

The build creates the platform-specific Python module extension (`.pyd`,
`.so`, or `.dylib`) and copies it into the project root.
