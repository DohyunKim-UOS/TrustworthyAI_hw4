# Problem 2 Plan: External Model and Dataset

## Selected model

I will use a custom small MLP model for CIFAR-10 classification.

The model is not included in the alpha-beta-CROWN `complete_verifier/models` directory. It will be created and trained separately, then saved as a PyTorch `.pth` checkpoint.

## Dataset

I will use the CIFAR-10 test set. This dataset is already supported by the alpha-beta-CROWN tutorial configuration, so I can focus on preparing an external model and configuration file.

## Model format

The model will be saved in PyTorch checkpoint format:

models/custom_cifar_mlp.pth

## Verification property

I will verify local robustness under an L-infinity perturbation.

Initial setting:

- norm: L-infinity
- epsilon: 1/255 or 2/255
- examples: 0 to 20
- timeout: 60 seconds per instance

## Reason for choosing this setup

I chose a small CIFAR-10 MLP because it is simple enough for complete verification but still demonstrates how to run alpha-beta-CROWN on an external model. CIFAR-10 is already supported by the tool's dataset loader, and using a custom PyTorch model satisfies the external model requirement.
