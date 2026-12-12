#include <pybind11/pybind11.h>
#include <pybind11/stl.h>

#include "config.h"
#include "MATH/matrix.h"
#include "Model/model.h"

namespace py = pybind11;

PYBIND11_MODULE(neural_network_cpp, module)
{
    module.doc() = "C++ neural network module";

    py::class_<NNConfig>(module, "NNConfig")
        .def(py::init<>())
        .def_readwrite("input_size", &NNConfig::input_size)
        .def_readwrite("hidden_size", &NNConfig::hidden_size)
        .def_readwrite("num_hidden_layers", &NNConfig::num_hidden_layers)
        .def_readwrite("output_size", &NNConfig::output_size)
        .def_readwrite("activation", &NNConfig::activation)
        .def_readwrite("use_bias", &NNConfig::use_bias)
        .def_readwrite("dropout", &NNConfig::dropout)
        .def_readwrite("weight_decay", &NNConfig::weight_decay)
        .def_readwrite("use_batch_norm", &NNConfig::use_batch_norm)
        .def_readwrite("batch_size", &NNConfig::batch_size)
        .def_readwrite("epochs", &NNConfig::epochs)
        .def_readwrite("learning_rate", &NNConfig::learning_rate)
        .def_readwrite("optimizer", &NNConfig::optimizer)
        .def_readwrite("loss_fn", &NNConfig::loss_fn)
        .def_readwrite("lr_step_size", &NNConfig::lr_step_size)
        .def_readwrite("lr_gamma", &NNConfig::lr_gamma)
        .def_readwrite("early_stopping_patience", &NNConfig::early_stopping_patience)
        .def_readwrite("random_seed", &NNConfig::random_seed)
        .def_readwrite("log_interval", &NNConfig::log_interval);

    py::class_<neural_network::Matrix>(module, "Matrix")
        .def(py::init<int, int>())
        .def_readwrite("rows", &neural_network::Matrix::rows)
        .def_readwrite("cols", &neural_network::Matrix::cols)
        .def_readwrite("data", &neural_network::Matrix::data)
        .def("fill_random", &neural_network::Matrix::FillRandom)
        .def("empty", &neural_network::Matrix::Empty)
        .def("relu", &neural_network::Matrix::relu)
        .def("sigmoid", &neural_network::Matrix::applySigmoid)
        .def("softmax", &neural_network::Matrix::softmax)
        .def("transpose", &neural_network::Matrix::transpose)
        .def("__str__", &neural_network::Matrix::toString);

    py::class_<neural_network::Model>(module, "Model")
        .def(py::init<NNConfig>())
        .def_readonly("config", &neural_network::Model::config)
        .def(
            "forward",
            [](neural_network::Model& model,
               const std::vector<std::vector<double>>& inputData)
                -> std::vector<std::vector<double>> {
                if (inputData.empty()) {
                    throw std::invalid_argument("Input matrix cannot be empty.");
                }

                const int rows = static_cast<int>(inputData.size());
                const int cols = static_cast<int>(inputData.front().size());
                if (cols == 0) {
                    throw std::invalid_argument("Input matrix rows cannot be empty.");
                }
                if (cols != model.config.input_size) {
                    throw std::invalid_argument(
                        "Input width must match NNConfig.input_size.");
                }

                neural_network::Matrix input(rows, cols);
                input.data = inputData;
                model.forward(input);
                return model.activations.back().data;
            });
}
