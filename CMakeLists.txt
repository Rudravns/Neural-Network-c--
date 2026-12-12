cmake_minimum_required(VERSION 3.20)
project(neural_network_cpp LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

find_package(Python3 REQUIRED COMPONENTS Interpreter Development.Module)

execute_process(
    COMMAND "${Python3_EXECUTABLE}" -m pybind11 --cmakedir
    OUTPUT_VARIABLE pybind11_DIR
    OUTPUT_STRIP_TRAILING_WHITESPACE
    COMMAND_ERROR_IS_FATAL ANY
)
find_package(pybind11 CONFIG REQUIRED)

pybind11_add_module(neural_network_cpp MODULE
    src/cpp/python_module.cpp
    src/cpp/MATH/matrix.cpp
    src/cpp/Model/model.cpp
)

target_include_directories(neural_network_cpp PRIVATE
    include
    include/MATH
    include/Model
)

if(MINGW)
    target_link_options(neural_network_cpp PRIVATE
        -static-libgcc
        -static-libstdc++
    )
endif()


