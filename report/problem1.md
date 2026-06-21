# Problem 1 Notes

## Models directory summary

| Directory | Model / setup type | Notes |
|---|---|---|
| cifar10_resnet | CIFAR-10 ResNet models | Image classification robustness examples |
| crown-ibp | CROWN-IBP related models | Bound propagation based verification |
| marabou_cifar10 | CIFAR-10 models related to Marabou comparison | Useful for comparing with Assignment #3 |
| non_relu | Non-ReLU networks | Used for testing nonlinear activation support |
| toy | Small toy models | Good for understanding the config format |

## Configuration files

alpha-beta-CROWN uses YAML configuration files to specify model path, dataset, verification property, and solver parameters.

## Difference from Marabou

Marabou generally uses SMT-style constraints and explicit input/output specifications, while alpha-beta-CROWN mainly uses YAML-based configuration and bound propagation / branch-and-bound.