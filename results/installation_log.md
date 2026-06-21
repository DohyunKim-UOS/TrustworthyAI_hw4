## Tutorial Example Result

I ran the provided tutorial configuration:

```bash
cd tools/alpha-beta-CROWN/complete_verifier
python abcrown.py --config exp_configs/tutorial_examples/cifar_resnet_2b.yaml

The run completed successfully on 100 verification instances.

Summary:

Final verified accuracy: 50.0%
Total instances: 100
Verified safe instances: 50
safe: 22
safe-incomplete: 28
Falsified unsafe instances: 40
unsafe-pgd: 40
Timeout / unknown instances: 10
Mean time for all instances: 17.1283 seconds
Max time: 132.4846 seconds

This confirms that alpha-beta-CROWN was installed correctly and can run a provided verification configuration using GPU acceleration.