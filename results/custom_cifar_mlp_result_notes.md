# Custom CIFAR MLP Verification Result

## Model

The external model is a custom CIFAR-10 MLP trained by myself.

Model path:

models/custom_cifar_mlp.pth

The model is not one of the original models included in the alpha-beta-CROWN models directory.

## Dataset

I used the CIFAR-10 test set.

The verification range was examples 0 to 20.

## Verification Property

I verified local robustness under an L-infinity perturbation.

- Norm: L-infinity
- Epsilon: 1/255
- Number of examples: 20
- Timeout: 60 seconds per instance

## Result Summary

The run completed successfully.

- Total instances: 20
- Total verified safe instances: 8
- Total falsified unsafe instances: 12
- Timeout: 0
- Final verified accuracy: 40.0%
- Mean time for all instances: 0.3398 seconds
- Maximum time: 0.9461 seconds

Detailed result types:

- unsafe-pgd: 12
- safe-incomplete: 8

The unsafe-pgd results mean that PGD attack found counterexamples for those instances. The safe-incomplete results mean that alpha-CROWN was able to verify the property using incomplete verification bounds without needing full branch-and-bound timeout.

## Interpretation

The custom MLP is relatively weak and has low CIFAR-10 accuracy, so many examples were falsified by PGD attack. However, the experiment still satisfies the assignment goal because it demonstrates how to run alpha-beta-CROWN on an external PyTorch model using a custom YAML configuration.

The verification was fast because the model is small. All 20 instances finished without timeout.
