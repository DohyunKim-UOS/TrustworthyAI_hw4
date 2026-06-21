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

총 100개 verification instance 실행

Verified / Safe: 50개
- safe: 22개
- safe-incomplete: 28개

Falsified / Unsafe: 40개
- unsafe-pgd: 40개

Timeout / Unknown: 10개
- unknown: 10개

Final verified acc: 50.0%
Mean time for all instances: 17.1283 seconds
Max time: 132.4846 seconds