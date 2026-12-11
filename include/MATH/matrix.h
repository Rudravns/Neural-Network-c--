#pragma once
#include <algorithm>
#include <cmath>
#include <vector>
#include <stdexcept>
#include <string> 

namespace neural_network {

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
    void softmax();

    std::string toString() const;
};

}
