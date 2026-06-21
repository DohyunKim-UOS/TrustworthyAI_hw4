# Assignment 4 Report: alpha-beta-CROWN Verification

## 1. Overview

In this assignment, I explored alpha-beta-CROWN, a neural network verifier based on bound propagation, alpha/beta optimization, and branch-and-bound. I first examined the provided models and YAML configuration files in the alpha-beta-CROWN repository. Then, I prepared my own external PyTorch model and ran verification on it using a custom YAML configuration.

The external model I used was a small MLP trained on CIFAR-10. I chose this model because it is simple enough to verify quickly, but it still satisfies the assignment requirement of using a model that is not already included in the alpha-beta-CROWN models directory.

## 2. Exploration of alpha-beta-CROWN

I explored the complete_verifier/models directory. The top-level model directories included bab_attack, cifar10_resnet, crown-ibp, custom_op, custom_specs, eran, l2_norm, marabou_cifar10, non_relu, oval, sdp, toy, and vnncomp22.

The included model files were mostly PyTorch checkpoint files. I found 24 .pth files, 1 .pt file, 8 .model files, 4 .py files, and several auxiliary files. This shows that alpha-beta-CROWN provides model examples in several formats, especially PyTorch-style checkpoints and benchmark-related files.

I also explored complete_verifier/exp_configs. The top-level configuration groups were BICCOS, GCP-CROWN, bab_attack, beta_crown, tutorial_examples, vnncomp21, vnncomp22, vnncomp23, vnncomp24, and vnncomp25. The largest group was BICCOS with 128 YAML files. Other groups included vnncomp22 and beta_crown with 27 YAML files each, and tutorial_examples with 18 YAML files.

From this exploration, I found that alpha-beta-CROWN is strongly configuration-oriented. The YAML files specify the model, dataset, perturbation specification, attack options, solver settings, and branch-and-bound parameters.

## 3. Tutorial Configuration Result

Before running my own model, I verified the installation by running the provided CIFAR-10 ResNet tutorial configuration:

python abcrown.py --config exp_configs/tutorial_examples/cifar_resnet_2b.yaml

This run completed on 100 verification instances. The final verified accuracy was 50.0 percent. Among the 100 instances, 50 were verified safe, 40 were falsified as unsafe by PGD attack, and 10 were unknown or timed out. The mean time over all instances was about 17.13 seconds, and the maximum time was about 132.48 seconds.

This confirmed that alpha-beta-CROWN was installed correctly and that GPU acceleration was working.

## 4. External Model and Verification Setup

For the external model, I trained a small CIFAR-10 MLP in PyTorch. The model architecture was:

- Flatten input image
- Linear layer from 3 x 32 x 32 to 128
- ReLU
- Linear layer from 128 to 64
- ReLU
- Linear layer from 64 to 10

The model was trained for 2 epochs on CIFAR-10. The training accuracy after epoch 2 was 48.66 percent, and the test accuracy was 47.86 percent. The model was saved as:

models/custom_cifar_mlp.pth

I created a custom alpha-beta-CROWN YAML configuration for this model. The verification setup was:

- Dataset: CIFAR-10
- Model format: PyTorch checkpoint
- Verification examples: 0 to 20
- Perturbation norm: L-infinity
- Epsilon: 1/255
- PGD steps: 100
- PGD restarts: 30
- Timeout: 60 seconds per instance
- Branching method: kfsb

The verification property was local robustness: for each selected CIFAR-10 input, the model should keep the same classification under all L-infinity perturbations within epsilon = 1/255.

## 5. External Model Verification Result

The custom CIFAR-10 MLP verification completed successfully on 20 examples.

The result summary was:

- Total instances: 20
- Verified safe instances: 8
- Falsified unsafe instances: 12
- Timeout: 0
- Final verified accuracy: 40.0 percent
- Mean time for all instances: about 0.36 seconds
- Maximum time: about 1.09 seconds

The 12 unsafe instances were reported as unsafe-pgd, meaning that PGD attack found counterexamples. The 8 safe instances were reported as safe-incomplete, meaning that the incomplete verifier was able to prove the property for those instances without needing a long complete branch-and-bound search.

The result is reasonable because the custom MLP is a small and weak model with relatively low CIFAR-10 accuracy. Since the model is not very robust, many examples were quickly falsified by PGD attack. At the same time, verification was very fast because the model architecture is small.

## 6. Comparison with Marabou

Compared with Marabou, alpha-beta-CROWN felt more configuration-oriented. In Marabou, the user usually works more directly with variables, equations, and constraints. This makes Marabou feel closer to an SMT-style verification workflow.

In alpha-beta-CROWN, most experiment settings are controlled through YAML files. The YAML configuration specifies the model path, dataset, input perturbation, attack settings, solver parameters, timeout, and branching strategy. This made it easier to modify experiments by editing configuration files rather than rewriting verification code.

Another difference is scalability. alpha-beta-CROWN is designed around bound propagation, alpha/beta optimization, GPU acceleration, and branch-and-bound. In my experiments, even the tutorial ResNet and my custom MLP could be run through the same command-line interface. The custom MLP verification was especially fast, with all 20 instances finishing in about one second or less per instance.

## 7. Strengths and Limitations

A major strength of alpha-beta-CROWN is that it provides many ready-to-use YAML configurations and benchmark examples. Once the environment and model definition are prepared, running verification is straightforward. It also provides useful output categories such as safe, safe-incomplete, unsafe-pgd, and unknown, which help interpret the verification result.

Another strength is performance. For my small custom MLP, verification was very fast. The PGD attack also quickly found counterexamples for non-robust inputs, which avoided unnecessary expensive verification.

However, I also observed some limitations. The installation process was sensitive to the CUDA and PyTorch version. Initially, torch.cuda.is_available returned False because the installed PyTorch CUDA build was not compatible with the NVIDIA driver. I had to reinstall PyTorch with a compatible CUDA build. Also, custom models require additional integration work, such as registering the model architecture in model_defs.py and making sure that the architecture exactly matches the saved checkpoint.

Overall, alpha-beta-CROWN was effective for running neural network verification experiments once the environment and YAML configuration were set up correctly.
