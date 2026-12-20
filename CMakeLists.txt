cmake_minimum_required(VERSION 3.24)

project(iranges
    VERSION 1.0.0
    DESCRIPTION "Building the iranges shared library"
    LANGUAGES CXX)

set(PYBIND11_FINDPYTHON ON)
find_package(pybind11 CONFIG REQUIRED)

include(FetchContent)

FetchContent_Declare(
    nclist
    GIT_REPOSITORY https://github.com/LTLA/nclist-cpp
    GIT_TAG v0.3.0
)

FetchContent_MakeAvailable(nclist)

pybind11_add_module(lib_iranges
    lib/src/coverage.cpp
    lib/src/interranges.cpp
    lib/src/nclsoverlaps.cpp
    lib/src/nclssearch.cpp
    lib/src/init.cpp
)

if(CMAKE_CXX_COMPILER_ID MATCHES "GNU|Clang")
    target_compile_options(lib_iranges PRIVATE -Wall -Wpedantic -Wextra)
endif()

set_property(TARGET lib_iranges PROPERTY CXX_STANDARD 17)
target_link_libraries(lib_iranges PRIVATE nclist)

install(TARGETS lib_iranges LIBRARY DESTINATION ${SKBUILD_PROJECT_NAME})
