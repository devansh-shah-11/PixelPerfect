#!/bin/bash
# One-time setup for running PixelPerfect on the NYU Langone HPC (not Cloud Bursting).
# Needs internet, so run it on a LOGIN node from the repo root:   bash hpc/langone/setup.sh
# Safe to re-run: every step skips what is already there. Takes ~30-60 min (about 25 GB of downloads).
# Everything goes under $BASE (default: your scratch). Override: BASE=/some/dir bash hpc/langone/setup.sh
set -euo pipefail

REPO="$(cd "$(dirname "$0")/../.." && pwd)"
if [ -z "${BASE:-}" ]; then
    for d in /gpfs/scratch/$USER /scratch/$USER; do [ -d "$d" ] && BASE=$d/pp && break; done
fi
: "${BASE:?no scratch dir found; run with BASE=/path/with/50GB/free}"
ENV_DIR=$BASE/env
AIRSIM=$BASE/airsim
export HF_HOME=$BASE/hf
mkdir -p "$BASE" "$AIRSIM/envs" "$AIRSIM/downloads" "$HF_HOME"
echo "repo=$REPO base=$BASE"

# 1. conda: use the cluster's if it is on PATH, else install Miniforge into $BASE
if ! command -v conda >/dev/null; then
    if [ ! -x "$BASE/miniforge/bin/conda" ]; then
        wget -q -O "$BASE/miniforge.sh" https://github.com/conda-forge/miniforge/releases/latest/download/Miniforge3-Linux-x86_64.sh
        bash "$BASE/miniforge.sh" -b -p "$BASE/miniforge"
    fi
    export PATH="$BASE/miniforge/bin:$PATH"
fi
source "$(conda info --base)/etc/profile.d/conda.sh"
[ -d "$ENV_DIR" ] || conda create -y -p "$ENV_DIR" python=3.11
conda activate "$ENV_DIR"

# 2. python packages (repo + simulator client). opencv falls back to headless if the node has no libGL.
pip install -q -e "$REPO[dev,vlm,quant,perception]" projectairsim==1.0.1 scipy requests ultralytics
python -c "import cv2" 2>/dev/null || { pip uninstall -y -q opencv-python; pip install -q opencv-python-headless; }
python -c "import projectairsim, commentjson, cv2, numpy, yaml, PIL, torch, transformers, sklearn; print('imports OK, torch', torch.__version__)"

# 3. simulator: Project AirSim v1.0.1 CityEnviron + the client repo (its sim_config templates are used by the job)
REL=https://github.com/iamaisim/ProjectAirSim/releases/download/v1.0.1
[ -d "$AIRSIM/ProjectAirSim" ] || git clone -q --branch v1.0.1 --depth 1 https://github.com/iamaisim/ProjectAirSim.git "$AIRSIM/ProjectAirSim"
if [ -z "$(find "$AIRSIM/envs/CityEnviron" -maxdepth 2 -name '*.sh' 2>/dev/null | head -1)" ]; then
    cd "$AIRSIM/downloads"
    wget -c -q "$REL/CityEnviron-Linux-1.0.1.zip.001"
    wget -c -q "$REL/CityEnviron-Linux-1.0.1.zip.002"
    cat CityEnviron-Linux-1.0.1.zip.001 CityEnviron-Linux-1.0.1.zip.002 > CityEnviron-Linux-1.0.1.zip
    unzip -q -o CityEnviron-Linux-1.0.1.zip -d "$AIRSIM/envs/CityEnviron"
    rm -f CityEnviron-Linux-1.0.1.zip*          # 6 GB of zips no longer needed
    cd "$REPO"
fi
find "$AIRSIM/envs/CityEnviron" -maxdepth 2 -name '*.sh' -exec chmod +x {} \; -print

# 4. model weights into HF_HOME (compute nodes may have no internet)
python - <<'EOF'
from huggingface_hub import snapshot_download
for m in ["depth-anything/Depth-Anything-V2-Metric-Outdoor-Small-hf",
          "Qwen/Qwen3-VL-2B-Instruct", "Qwen/Qwen3-VL-8B-Instruct"]:
    print("model:", snapshot_download(m))
EOF

echo "SETUP DONE. Next:  sbatch -p <gpu partition> hpc/langone/run.sbatch"
