#pragma once
#include "../MATH/matrix.h"
#include "../config.h"
#include "vector"

namespace neural_network {

struct Model
{
    NNConfig config;

    std::vector<Matrix> weightsHidden;
    Matrix weightsOutput;

    std::vector<Matrix> biasesHidden;
    Matrix biasOutput;

    std::vector<Matrix> preActivations;
    std::vector<Matrix> activations;

    Model(NNConfig cfg);

    void forward(const Matrix &input);
};

}