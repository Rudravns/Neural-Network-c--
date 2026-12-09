# C++ Neural Network --- Development Roadmap

> **Purpose:** A personal implementation plan for building a neural
> network in C++ from the ground up. This is a project roadmap, not a
> README or a guide for someone using the finished project.
>
> **Target:** A small, fully connected neural network that can classify
> MNIST handwritten digits. Implement the core math, forward pass,
> backpropagation, and training loop yourself. Use C++ and the standard
> library first; avoid a machine-learning framework.

------------------------------------------------------------------------

## Project goal

Build a neural network that:

-   Loads and preprocesses the MNIST dataset.
-   Supports configurable input, hidden, and output layer sizes.
-   Performs forward propagation.
-   Calculates a loss value.
-   Computes gradients with backpropagation.
-   Updates weights and biases using mini-batch gradient descent.
-   Evaluates accuracy on data that was not used for training.
-   Saves and loads trained parameters.

**Suggested first architecture**

``` text
784 inputs → 128 hidden neurons → 64 hidden neurons → 10 outputs
                 ReLU              ReLU             Softmax
```

Start with this fixed architecture. Make the layer sizes configurable
only after the basic network works.

------------------------------------------------------------------------

## Phase 1 --- Set up the C++ project

### Tasks

-   [ ] Create a C++ project with a `src/`, `include/`, `tests/`, and
    `data/` directory.
-   [ ] Configure a build system with CMake.
-   [ ] Choose a C++ standard (C++17 is a reasonable baseline).
-   [ ] Set up a debug build with compiler warnings enabled.
-   [ ] Add a small executable that builds and runs.
-   [ ] Set up Git and make an initial commit.

### Suggested structure

``` text
NeuralNetwork/
├── CMakeLists.txt
├── data/
├── include/
│   ├── Matrix.h
│   ├── Activations.h
│   ├── Loss.h
│   ├── Layer.h
│   └── NeuralNetwork.h
├── src/
│   ├── Matrix.cpp
│   ├── Activations.cpp
│   ├── Loss.cpp
│   ├── Layer.cpp
│   ├── NeuralNetwork.cpp
│   └── main.cpp
└── tests/
    ├── matrix_tests.cpp
    └── gradient_tests.cpp
```

You can change this structure as the project grows. Avoid creating a
class for every tiny operation.

**Milestone:** The project builds cleanly, and you understand how to add
and compile a new source file.

------------------------------------------------------------------------

## Phase 2 --- Build the numerical foundation

A neural network is mostly matrix operations and functions applied to
numbers. Get these working before implementing the network itself.

### Tasks

-   [ ] Decide how to represent a matrix. Start with a flat
    `std::vector<double>` and store the row and column counts.
-   [ ] Implement matrix indexing safely.
-   [ ] Implement matrix creation and initialization.
-   [ ] Implement matrix addition and subtraction.
-   [ ] Implement scalar multiplication.
-   [ ] Implement matrix multiplication.
-   [ ] Implement transpose.
-   [ ] Implement element-wise operations.
-   [ ] Implement a way to calculate the sum and mean of values.
-   [ ] Add tests for every operation.

### Important design decision

For a matrix with `rows` rows and `cols` columns, a flat vector can
store element `(r, c)` at:

``` cpp
data[r * cols + c]
```

Keep the dimensions and storage together so invalid shapes can be
detected.

### Test cases

-   [ ] Verify that adding matrices with matching dimensions works.
-   [ ] Verify that incompatible dimensions are rejected.
-   [ ] Verify matrix multiplication using a small hand-calculated
    example.
-   [ ] Verify transpose on a non-square matrix.
-   [ ] Test matrices containing zero, negative, and fractional values.

**Milestone:** Your matrix operations produce correct results on small
examples. Do not move on while these tests are failing.

------------------------------------------------------------------------

## Phase 3 --- Implement neural-network functions

Implement these as independent functions before connecting them to
layers.

### Activation functions

-   [ ] Implement ReLU.
-   [ ] Implement the derivative of ReLU.
-   [ ] Implement sigmoid and its derivative (useful for learning, even
    if the first network uses ReLU).
-   [ ] Implement softmax.
-   [ ] Make softmax numerically stable by subtracting the largest input
    value before exponentiating.

### Loss function

-   [ ] Implement cross-entropy loss for multi-class classification.
-   [ ] Handle probabilities safely to avoid taking the logarithm of
    zero.
-   [ ] Test the loss using small, known prediction/label examples.

### Key concept

The output layer will produce 10 scores, one for each digit. Softmax
converts those scores into a probability distribution. Cross-entropy
measures how far that prediction is from the correct class.

**Milestone:** Each function works independently and has tests,
including edge cases.

------------------------------------------------------------------------

## Phase 4 --- Build a single layer

Create a dense (fully connected) layer.

A dense layer calculates:

\[ Z = XW + b \]

Then it applies an activation function:

\[ A = f(Z) \]

Where:

-   `X` is the input batch.
-   `W` is the weight matrix.
-   `b` is the bias.
-   `Z` is the result before activation.
-   `A` is the output after activation.

### Tasks

-   [ ] Decide on a consistent matrix shape convention and document it.
-   [ ] Store weights and biases in the layer.
-   [ ] Initialize weights with a suitable random initialization method.
-   [ ] Initialize biases.
-   [ ] Implement the forward pass.
-   [ ] Store the values needed later for backpropagation (for example,
    the input and pre-activation values).
-   [ ] Test the layer with tiny matrices whose outputs can be
    calculated by hand.

**Milestone:** A layer accepts an input batch and returns the expected
output.

------------------------------------------------------------------------

## Phase 5 --- Connect layers into a neural network

### Tasks

-   [ ] Create a `NeuralNetwork` abstraction that owns an ordered
    sequence of layers.
-   [ ] Allow the network to run a forward pass through every layer.
-   [ ] Use ReLU in hidden layers.
-   [ ] Use softmax for the final classification output.
-   [ ] Check that the output shape matches the number of classes.
-   [ ] Test the complete network using a small synthetic input.

**Milestone:** You can pass an input through multiple layers and receive
10 output probabilities.

------------------------------------------------------------------------

## Phase 6 --- Implement backpropagation

This is the most important learning stage. Backpropagation calculates
how much each weight and bias contributed to the network's error.

### Tasks

-   [ ] Work out the gradient equations for your chosen layer shapes and
    activation functions.
-   [ ] Implement the output-layer gradient for softmax with
    cross-entropy.
-   [ ] Implement the gradient through ReLU.
-   [ ] Calculate gradients for each layer's weights and biases.
-   [ ] Propagate the gradient backward through the network.
-   [ ] Keep gradient calculation separate from parameter updates.
-   [ ] Check gradients using a numerical gradient check on a tiny
    network.

### Numerical gradient checking

For a small network, slightly change one parameter in the positive and
negative directions and estimate its derivative:

\[ `\frac{\partial L}{\partial w}`{=tex} `\approx`{=tex}
`\frac{L(w+\epsilon)-L(w-\epsilon)}{2\epsilon}`{=tex} \]

Compare this estimate with the gradient produced by backpropagation.
They should be close, allowing for small floating-point differences.

**Milestone:** Your analytical gradients agree with numerical gradient
checks on a tiny network. This is much more reliable than trying to
debug a full training run.

------------------------------------------------------------------------

## Phase 7 --- Create the training loop

### Tasks

-   [ ] Implement mini-batch selection.
-   [ ] Shuffle the training examples between epochs.
-   [ ] Run the forward pass for each batch.
-   [ ] Calculate the batch loss.
-   [ ] Run backpropagation.
-   [ ] Update weights and biases using gradient descent.
-   [ ] Add a configurable learning rate.
-   [ ] Track average loss per epoch.
-   [ ] Print training progress at a useful interval.

The basic parameter update is:

\[ W
`\leftarrow `{=tex}W-`\eta`{=tex}`\frac{\partial L}{\partial W}`{=tex}
\]

\[ b
`\leftarrow `{=tex}b-`\eta`{=tex}`\frac{\partial L}{\partial b}`{=tex}
\]

Here, (`\eta`{=tex}) is the learning rate.

### Initial experiment settings

Use these only as a starting point; adjust them based on your results.

  Setting                      Starting value
  -------------------------- ----------------
  Hidden layers                             2
  Neurons per hidden layer            128, 64
  Activation                             ReLU
  Output activation                   Softmax
  Loss                          Cross-entropy
  Optimizer                    Mini-batch SGD
  Learning rate                          0.01
  Batch size                               32
  Epochs                                    5

**Milestone:** Training loss decreases on a small dataset. If it does
not, debug with a tiny dataset before attempting full MNIST.

------------------------------------------------------------------------

## Phase 8 --- Load and preprocess MNIST

Do not mix dataset parsing with neural-network math. Keep the
data-loading code separate.

### Tasks

-   [ ] Obtain the MNIST dataset from a reputable source.
-   [ ] Understand its image and label file formats.
-   [ ] Write a loader for the image files.
-   [ ] Write a loader for the label files.
-   [ ] Convert each 28 × 28 image into a 784-value input.
-   [ ] Normalize pixel values from `[0, 255]` to `[0, 1]`.
-   [ ] Convert each label into the representation expected by your loss
    function.
-   [ ] Separate training data from test data.
-   [ ] Print a few loaded examples or inspect their dimensions to
    confirm parsing is correct.

**Milestone:** You can load examples and verify that each image has 784
input values and a valid digit label.

------------------------------------------------------------------------

## Phase 9 --- Train and evaluate on MNIST

### Tasks

-   [ ] Train using the MNIST training set.
-   [ ] Record training loss after each epoch.
-   [ ] Calculate classification accuracy on the test set.
-   [ ] Make sure test examples are not used to update the weights.
-   [ ] Print several predictions alongside their correct labels.
-   [ ] Record the model configuration and results so experiments can be
    compared.

### Questions to investigate

-   Does the loss decrease consistently?
-   Does test accuracy improve as training progresses?
-   Does performance stop improving after a certain number of epochs?
-   Do changes to the learning rate or hidden-layer sizes help?

**Milestone:** Your network can train on MNIST and produce sensible
predictions on examples it did not train on.

------------------------------------------------------------------------

## Phase 10 --- Save, load, and clean up

### Tasks

-   [ ] Save each layer's weights and biases to a file.
-   [ ] Save enough metadata to reconstruct the architecture.
-   [ ] Load a saved model and verify that its predictions match the
    original model.
-   [ ] Keep training, evaluation, data loading, and model serialization
    as separate responsibilities.
-   [ ] Add error handling for missing files and invalid dimensions.
-   [ ] Review memory ownership and avoid unnecessary copies.
-   [ ] Add a short experiment log containing settings and results.

**Milestone:** You can train a model, close the program, load the saved
parameters, and make predictions again.

------------------------------------------------------------------------

## Phase 11 --- Optional improvements

Only start these after the basic network trains correctly.

-   [ ] Add Xavier and He weight initialization.
-   [ ] Add momentum-based SGD.
-   [ ] Add the Adam optimizer.
-   [ ] Add learning-rate scheduling.
-   [ ] Add dropout.
-   [ ] Support more activation functions.
-   [ ] Support arbitrary network architectures.
-   [ ] Add a simple image viewer for MNIST predictions.
-   [ ] Profile matrix operations and optimize bottlenecks.
-   [ ] Compare your implementation's results with a reference
    implementation.

------------------------------------------------------------------------

## Completion checklist

The first version is complete when all of these are true:

-   [ ] Matrix operations pass their tests.
-   [ ] Activation and loss functions pass their tests.
-   [ ] A dense layer produces correct outputs.
-   [ ] Backpropagation passes numerical gradient checks.
-   [ ] The training loop reduces loss on a small dataset.
-   [ ] MNIST loads and preprocesses correctly.
-   [ ] The network trains and is evaluated on held-out data.
-   [ ] The model can be saved and loaded without changing its
    predictions.

## Suggested working order

Follow the phases in order. Keep each milestone small and testable. In
particular, do not jump straight to MNIST training: most difficult
neural-network bugs come from matrix shapes, gradient calculations, or
data formatting, and small tests make those problems much easier to
isolate.
