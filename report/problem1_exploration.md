# Problem 1: Exploration of alpha-beta-CROWN Models and Configurations

## 1. Models Directory

I explored the complete_verifier/models directory in the alpha-beta-CROWN repository.

The top-level model directories were:

- bab_attack
- cifar10_resnet
- crown-ibp
- custom_op
- custom_specs
- eran
- l2_norm
- marabou_cifar10
- non_relu
- oval
- sdp
- toy
- vnncomp22

These directories show that alpha-beta-CROWN provides several types of model examples and benchmark setups. For example, cifar10_resnet contains CIFAR-10 ResNet models, toy contains small example models, non_relu contains models with non-ReLU activations, and marabou_cifar10 provides CIFAR-10 models related to Marabou-style comparison. There are also directories for custom operators, custom specifications, L2-norm verification, and VNN-COMP benchmark models.

I also checked the file extensions inside the models directory. The result was:

| Extension | Count |
|---|---:|
| .pth | 24 |
| .model | 8 |
| .py | 4 |
| .pkl | 4 |
| .md | 2 |
| [no extension] | 1 |
| .pt | 1 |

This shows that the included models directory mostly contains PyTorch checkpoint files such as .pth and .pt, along with model definition files and benchmark-related files.

## 2. Configuration Files

I explored the complete_verifier/exp_configs directory.

The top-level configuration groups were:

- BICCOS
- GCP-CROWN
- bab_attack
- beta_crown
- tutorial_examples
- vnncomp21
- vnncomp22
- vnncomp23
- vnncomp24
- vnncomp25

I counted the number of YAML files in each group:

| Configuration group | Number of YAML files |
|---|---:|
| BICCOS | 128 |
| vnncomp22 | 27 |
| beta_crown | 27 |
| tutorial_examples | 18 |
| vnncomp21 | 14 |
| vnncomp23 | 13 |
| GCP-CROWN | 13 |
| vnncomp25 | 9 |
| vnncomp24 | 8 |
| bab_attack | 6 |

This shows that alpha-beta-CROWN provides many YAML configuration files for different verification settings, including tutorials, Beta-CROWN experiments, BICCOS, GCP-CROWN, attack-related configurations, and VNN-COMP benchmark configurations.

## 3. Example YAML Configuration

I inspected the tutorial configuration:

complete_verifier/exp_configs/tutorial_examples/cifar_resnet_2b.yaml

The YAML file specifies the model, dataset, perturbation specification, attack parameters, solver settings, and branch-and-bound settings.

The main parts of this configuration are:

- model
  - model name: resnet2b
  - model path: models/cifar10_resnet/resnet2b.pth

- data
  - dataset: CIFAR
  - normalization mean: [0.4914, 0.4822, 0.4465]
  - normalization std: [0.2471, 0.2435, 0.2616]
  - verification range: examples 0 to 100

- specification
  - norm: L-infinity
  - epsilon: 0.00784313725490196, which is 2/255

- attack
  - PGD steps: 100
  - PGD restarts: 30

- solver
  - batch size: 2048
  - alpha-CROWN iterations: 100
  - beta-CROWN iterations: 20

- bab
  - timeout: 120 seconds
  - branching method: kfsb
  - candidates: 3

This confirms that alpha-beta-CROWN is mainly controlled through YAML configuration files. The user does not need to manually define every verification constraint in code. Instead, the model path, dataset, perturbation radius, attack settings, solver options, and branch-and-bound parameters are described in the YAML file.

## 4. Difference from Marabou

Marabou uses an SMT-style approach, where the neural network and verification property are represented as constraints. In contrast, alpha-beta-CROWN uses linear relaxation, bound propagation, alpha/beta optimization, and branch-and-bound.

From a practical user perspective, Marabou feels more constraint-oriented. The user often thinks in terms of variables, equations, and constraints. Alpha-beta-CROWN feels more configuration-oriented. The main experiment settings are written in YAML files, including the model path, dataset, verification property, perturbation radius, attack settings, solver parameters, and timeout.

This makes alpha-beta-CROWN convenient for running many benchmark-style verification experiments by modifying configuration files. It also makes it easier to compare different solver settings, because many options can be changed directly in YAML.

## 5. Tutorial Run Result

I ran the tutorial configuration with the following command:

python abcrown.py --config exp_configs/tutorial_examples/cifar_resnet_2b.yaml

The run completed successfully on 100 verification instances.

The summary was:

- Total instances: 100
- Total verified safe instances: 50
  - safe: 22
  - safe-incomplete: 28
- Total falsified unsafe instances: 40
  - unsafe-pgd: 40
- Timeout / unknown instances: 10
- Final verified accuracy: 50.0%
- Mean time for all instances: 17.1283 seconds
- Maximum time: 132.4846 seconds

This result confirms that the installation worked correctly and that alpha-beta-CROWN could run a provided verification configuration using GPU acceleration.
