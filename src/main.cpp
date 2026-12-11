#include <iostream>
#include "matrix.h"
#include "config.h"




int main() {
    // Your code here

    Matrix mat(3, 3);
    mat.FillRandom();

    std::cout << mat.toString() << std::endl;
    return 0;
}