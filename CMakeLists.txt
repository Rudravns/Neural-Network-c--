cmake_minimum_required(VERSION 3.20)
project(neural_network_cpp LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

find_package(Python3 REQUIRED COMPONENTS Interpreter Development.Module)

execute_process(
    COMMAND "${Python3_EXECUTABLE}" -c "import pybind11; print(pybind11.get_cmake_dir())"
    OUTPUT_VARIABLE pybind11_DIR
    OUTPUT_STRIP_TRAILING_WHITESPACE
    COMMAND_ERROR_IS_FATAL ANY
)
find_package(pybind11 CONFIG REQUIRED)

pybind11_add_module(_native MODULE
    cpp/bindings.cpp
    cpp/src/matrix.cpp
    cpp/src/model.cpp
)

target_include_directories(_native PRIVATE
    cpp/include
)

if(MINGW)
    target_link_options(_native PRIVATE
        -static-libgcc
        -static-libstdc++
    )

    get_filename_component(MINGW_BIN_DIR "${CMAKE_CXX_COMPILER}" DIRECTORY)
    set(WINPTHREAD_DLL "${MINGW_BIN_DIR}/libwinpthread-1.dll")
    if(EXISTS "${WINPTHREAD_DLL}")
        add_custom_command(TARGET _native POST_BUILD
            COMMAND "${CMAKE_COMMAND}" -E copy_if_different
                "${WINPTHREAD_DLL}"
                "$<TARGET_FILE_DIR:_native>/libwinpthread-1.dll"
        )
    endif()
endif()

set(PYTHON_PACKAGE_DIR "${CMAKE_CURRENT_SOURCE_DIR}/python/neural_network")
set_target_properties(_native PROPERTIES
    LIBRARY_OUTPUT_DIRECTORY "${PYTHON_PACKAGE_DIR}"
    RUNTIME_OUTPUT_DIRECTORY "${PYTHON_PACKAGE_DIR}"
)

foreach(configuration DEBUG RELEASE RELWITHDEBINFO MINSIZEREL)
    set_target_properties(_native PROPERTIES
        LIBRARY_OUTPUT_DIRECTORY_${configuration} "${PYTHON_PACKAGE_DIR}"
        RUNTIME_OUTPUT_DIRECTORY_${configuration} "${PYTHON_PACKAGE_DIR}"
    )
endforeach()

