#include <cmath>
#include <vector>
#include <stdexcept>

struct Matrix {
    int rows;
    int cols;
    std::vector<std::vector<double>> data;

    // Constructor
    Matrix(int r, int c);

    void FillRandom();
    void Empty();

    // Function to apply the sigmoid activation function to each element
    void applySigmoid();

    void add(const Matrix& other);
    void subtract(const Matrix &other);

    void multiply(const Matrix& other);
    void multiply(const double scalar);

    void transpose();
};
