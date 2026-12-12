#pragma once

#include <string>
#include <vector>

struct NNConfig
{
    // --- Architecture ---
    int input_size = 784;
    int hidden_size = 256; // Used if all hidden layers share the same width
    int num_hidden_layers = 2;
    int output_size = 10;
    std::string activation = "relu"; // e.g., "relu", "tanh", "sigmoid", "gelu"
    bool use_bias = true;

    // --- Regularization ---
    double dropout = 0.2;
    double weight_decay = 1e-4; // L2 regularization strength
    bool use_batch_norm = false;

    // --- Training & Optimization ---
    int batch_size = 64;
    int epochs = 50;
    double learning_rate = 0.001;
    std::string optimizer = "adam";        // e.g., "sgd", "adam", "adamw"
    std::string loss_fn = "cross_entropy"; // e.g., "mse", "cross_entropy"

    // --- Learning Rate Schedule & Stopping ---
    int lr_step_size = 15;           // Decay LR every N epochs
    double lr_gamma = 0.5;           // Multiply LR by this factor on decay
    int early_stopping_patience = 5; // Stop if val loss doesn't improve

    // --- Runtime & Logging ---
    int random_seed = 42;
    int log_interval = 5; // Print metrics every N epochs
};
    