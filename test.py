import shutil
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent

ABCROWN_DIR = ROOT / "tools" / "alpha-beta-CROWN"
COMPLETE_VERIFIER_DIR = ABCROWN_DIR / "complete_verifier"

MODEL_SRC = ROOT / "models" / "custom_cifar_mlp.pth"
CONFIG_SRC = ROOT / "configs" / "custom_cifar_mlp.yaml"

MODEL_DST = COMPLETE_VERIFIER_DIR / "models" / "custom_cifar_mlp" / "custom_cifar_mlp.pth"
CONFIG_DST = COMPLETE_VERIFIER_DIR / "exp_configs" / "tutorial_examples" / "custom_cifar_mlp.yaml"
MODEL_DEFS = COMPLETE_VERIFIER_DIR / "model_defs.py"

RESULTS_DIR = ROOT / "results"
LOG_FILE = RESULTS_DIR / "test_custom_cifar_mlp.log"

PATCH_MARKER = "# ---- CustomCIFARMLP for Assignment 4 ----"

MODEL_DEF_PATCH = r'''

# ---- CustomCIFARMLP for Assignment 4 ----
import torch.nn as nn


class CustomCIFARMLP(nn.Module):
    def __init__(self):
        super(CustomCIFARMLP, self).__init__()
        self.net = nn.Sequential(
            nn.Flatten(),
            nn.Linear(3 * 32 * 32, 128),
            nn.ReLU(),
            nn.Linear(128, 64),
            nn.ReLU(),
            nn.Linear(64, 10),
        )

    def forward(self, x):
        return self.net(x)


def custom_cifar_mlp():
    return CustomCIFARMLP()
'''


def require_path(path: Path, description: str):
    if not path.exists():
        raise FileNotFoundError(f"Missing {description}: {path}")


def prepare_files():
    require_path(COMPLETE_VERIFIER_DIR, "alpha-beta-CROWN complete_verifier directory")
    require_path(MODEL_SRC, "custom model checkpoint")
    require_path(CONFIG_SRC, "custom YAML configuration")
    require_path(MODEL_DEFS, "alpha-beta-CROWN model_defs.py")

    MODEL_DST.parent.mkdir(parents=True, exist_ok=True)
    CONFIG_DST.parent.mkdir(parents=True, exist_ok=True)
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    shutil.copy2(MODEL_SRC, MODEL_DST)
    shutil.copy2(CONFIG_SRC, CONFIG_DST)

    text = MODEL_DEFS.read_text()
    if PATCH_MARKER not in text:
        with MODEL_DEFS.open("a") as f:
            f.write(MODEL_DEF_PATCH)

    print("Prepared custom model and YAML configuration.")
    print(f"Model copied to: {MODEL_DST}")
    print(f"Config copied to: {CONFIG_DST}")


def run_verifier():
    command = [
        sys.executable,
        "abcrown.py",
        "--config",
        "exp_configs/tutorial_examples/custom_cifar_mlp.yaml",
    ]

    print("Running alpha-beta-CROWN:")
    print(" ".join(command))

    with LOG_FILE.open("w") as log:
        process = subprocess.Popen(
            command,
            cwd=COMPLETE_VERIFIER_DIR,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1,
        )

        assert process.stdout is not None

        for line in process.stdout:
            print(line, end="")
            log.write(line)

        return_code = process.wait()

    if return_code != 0:
        raise subprocess.CalledProcessError(return_code, command)

    print(f"\nVerification log saved to: {LOG_FILE}")


def main():
    prepare_files()
    run_verifier()


if __name__ == "__main__":
    main()
