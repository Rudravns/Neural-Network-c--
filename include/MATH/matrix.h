#pragma once

#include <cmath>
#include <vector>
#include <stdexcept>
#include <string> 

struct Matrix {
    int rows;
    int cols;
    std::vector<std::vector<double>> data;

    // Constructor
    Matrix(int r, int c);

    void FillRandom();
    void Empty();

    void add(const Matrix& other);
    void subtract(const Matrix &other);

    void multiply(const Matrix& other);
    void multiply(const double scalar);

    void transpose();

    void relu();
    void applySigmoid();

    std::string toString() const;
};
