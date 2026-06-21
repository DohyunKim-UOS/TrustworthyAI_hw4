# Assignment 4: alpha-beta-CROWN Verification

This repository contains my solution for Assignment 4 in Reliable and Trustworthy Artificial Intelligence.

The goal of this assignment is to explore alpha-beta-CROWN and run it on an external model and dataset.

## Project Overview

I used alpha-beta-CROWN to verify a custom CIFAR-10 MLP model.

The external model is a small PyTorch MLP trained by myself. It is not one of the original models included in the alpha-beta-CROWN models directory.

## Main Components

- src/train_custom_cifar_mlp.py
  - Trains a small MLP model on CIFAR-10.

- models/custom_cifar_mlp.pth
  - The trained PyTorch checkpoint.

- configs/custom_cifar_mlp.yaml
  - YAML configuration used to run alpha-beta-CROWN on the custom model.

- test.py
  - Prepares the custom model and YAML file for alpha-beta-CROWN and runs verification.

- results/
  - Contains training logs, tutorial verification logs, and custom model verification results.

- report/
  - Contains intermediate notes and the final report source.

## Environment Setup

This project assumes that alpha-beta-CROWN is cloned under:

tools/alpha-beta-CROWN

I used the alpha-beta-CROWN virtual environment.

Setup steps:

1. Clone alpha-beta-CROWN.

git clone --recursive https://github.com/Verified-Intelligence/alpha-beta-CROWN.git tools/alpha-beta-CROWN

2. Install dependencies using uv inside the alpha-beta-CROWN directory.

cd tools/alpha-beta-CROWN
uv sync
source .venv/bin/activate

3. If PyTorch CUDA is not compatible with the installed NVIDIA driver, reinstall PyTorch with a CUDA version compatible with the driver.

For my environment, I used a CUDA-compatible PyTorch build and confirmed:

torch.cuda.is_available() == True

## Training the Custom Model

From the project root:

source tools/alpha-beta-CROWN/.venv/bin/activate

python src/train_custom_cifar_mlp.py --epochs 2 --output models/custom_cifar_mlp.pth

The trained model is saved to:

models/custom_cifar_mlp.pth

## Running Verification

From the project root:

source tools/alpha-beta-CROWN/.venv/bin/activate

python test.py

The test script copies the custom model and YAML configuration into the alpha-beta-CROWN directory, patches model_defs.py if necessary, and runs:

python abcrown.py --config exp_configs/tutorial_examples/custom_cifar_mlp.yaml

The verification log is saved to:

results/test_custom_cifar_mlp.log

## Custom Verification Result

The custom CIFAR-10 MLP was verified on 20 CIFAR-10 test examples with L-infinity perturbation epsilon = 1/255.

Result summary:

- Total instances: 20
- Verified safe instances: 8
- Falsified unsafe instances: 12
- Timeout: 0
- Final verified accuracy: 40.0%
- Mean time for all instances: about 0.36 seconds
- Maximum time: about 1.09 seconds

The unsafe instances were found by PGD attack. The safe instances were reported as safe-incomplete.

## Notes

The custom model is intentionally small so that verification can finish quickly. Its classification accuracy is not high, but it satisfies the assignment goal of running alpha-beta-CROWN on an external PyTorch model.
