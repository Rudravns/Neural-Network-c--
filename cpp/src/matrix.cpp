#include "matrix.h"

namespace neural_network {

Matrix::Matrix(int r, int c) : rows(r), cols(c) {
    if (r <= 0 || c <= 0) {
        throw std::invalid_argument("Matrix dimensions must be positive.");
    }
    data = std::vector<std::vector<double>>(r, std::vector<double>(c, 0.0));
}

void Matrix::FillRandom() {
    for (int i = 0; i < rows; ++i) {
        for (int j = 0; j < cols; ++j) {
            data[i][j] = static_cast<double>(rand()) / RAND_MAX; // Random values between 0 and 1
        }
    }
}

void Matrix::Empty() {
    for (int i = 0; i < rows; ++i) {
        for (int j = 0; j < cols; ++j) {
            data[i][j] = 0.0;
        }
    }
}

void Matrix::add(const Matrix& other) {
    const bool isBiasRow = other.rows == 1 && other.cols == cols;
    if (!isBiasRow && (rows != other.rows || cols != other.cols)) {
        throw std::invalid_argument("Matrix dimensions must match for addition.");
    }
    for (int i = 0; i < rows; ++i) {
        for (int j = 0; j < cols; ++j) {
            data[i][j] += isBiasRow ? other.data[0][j] : other.data[i][j];
        }
    }
}

void Matrix::subtract(const Matrix &other) {
    if (rows != other.rows || cols != other.cols) {
        throw std::invalid_argument("Matrix dimensions must match for subtraction.");
    }
    for (int i = 0; i < rows; ++i) {
        for (int j = 0; j < cols; ++j) {
            data[i][j] -= other.data[i][j];
        }
    }
}

void Matrix::multiply(const Matrix &other)
{
    if (cols != other.rows)
    {
        throw std::invalid_argument("Matrix dimensions must match for multiplication.");
    }
    Matrix result(rows, other.cols);
    for (int i = 0; i < rows; ++i)
    {
        for (int j = 0; j < other.cols; ++j)
        {
            for (int k = 0; k < cols; ++k)
            {
                result.data[i][j] += data[i][k] * other.data[k][j];
            }
        }
    }
    *this = result;
}

void Matrix::multiply(const double scalar) {
    for (int i = 0; i < rows; ++i) {
        for (int j = 0; j < cols; ++j) {
            data[i][j] *= scalar;
        }
    }
}

void Matrix::transpose() {
    std::vector<std::vector<double>> transposed(cols, std::vector<double>(rows));
    for (int i = 0; i < rows; ++i) {
        for (int j = 0; j < cols; ++j) {
            transposed[j][i] = data[i][j];
        }
    }
    data = transposed;
    std::swap(rows, cols);
}


void Matrix::relu() {
    for (int i = 0; i < rows; ++i) {
        for (int j = 0; j < cols; ++j) {
            data[i][j] = std::max(0.0, data[i][j]);
        }
    }
}

void Matrix::applySigmoid()
{
    for (int i = 0; i < rows; ++i)
    {
        for (int j = 0; j < cols; ++j)
        {
            data[i][j] = 1.0 / (1.0 + std::exp(-data[i][j]));
        }
    }
}

void Matrix::softmax() {
    for (int i = 0; i < rows; ++i) {
        double maxVal = *std::max_element(data[i].begin(), data[i].end());
        double sumExp = 0.0;
        for (int j = 0; j < cols; ++j) {
            data[i][j] = std::exp(data[i][j] - maxVal); // Subtract max for numerical stability
            sumExp += data[i][j];
        }
        for (int j = 0; j < cols; ++j) {
            data[i][j] /= sumExp;
        }
    }
}

std::string Matrix::toString() const {
    std::string result;
    
    for (const auto& row : data) {
        result += "[ ";
        for (const auto& val : row) {
            result += std::to_string(val) + " ";
        }
        result += "]\n";
    }
    return result;
}

}