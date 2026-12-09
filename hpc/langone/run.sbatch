#!/bin/bash
# Run any PixelPerfect command against a live Project AirSim (CityEnviron) on the NYU Langone HPC.
# Copy of hpc/airsim_job.sbatch with Langone paths; needs hpc/langone/setup.sh to have finished.
# Submit from the repo root, with a GPU partition from `sinfo` (the partition is not set here on purpose):
#   sbatch -p <gpu partition> hpc/langone/run.sbatch                     # default: 5-flight smoke sweep
#   sbatch -p <gpu partition> --time=03:00:00 --export=ALL,CMD="python -m eval.sweep --config configs/sweeps/<x>.yaml" hpc/langone/run.sbatch
# Sweeps resume, so a job that runs out of time can simply be resubmitted with the same command.
#
#SBATCH --job-name=pp-airsim
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=8
#SBATCH --mem=64G
#SBATCH --time=00:30:00
#SBATCH --output=logs/%x-%j.out

set -uo pipefail
REPO="${SLURM_SUBMIT_DIR:-$(pwd)}"
if [ -z "${BASE:-}" ]; then
    for d in /gpfs/scratch/$USER /scratch/$USER; do [ -d "$d/pp" ] && BASE=$d/pp && break; done
fi
: "${BASE:?run hpc/langone/setup.sh first (or pass BASE=...)}"
AIRSIM=$BASE/airsim
CMD="${CMD:-python -m eval.sweep --config configs/sweeps/airsim_smoke.yaml}"
export HF_HOME=$BASE/hf HF_HUB_OFFLINE=1 QT_QPA_PLATFORM=offscreen
WORK="$REPO/results/airsim_job_${SLURM_JOB_ID:-local}"
export PP_SIM_CONFIGS=$WORK/sim_config
mkdir -p "$WORK/bin"
printf '#!/bin/sh\necho "$HOME"\n' > "$WORK/bin/xdg-user-dir"; chmod +x "$WORK/bin/xdg-user-dir"
export PATH="$WORK/bin:$PATH"

# environment
command -v conda >/dev/null || export PATH="$BASE/miniforge/bin:$PATH"
source "$(conda info --base)/etc/profile.d/conda.sh"
conda activate "$BASE/env" || { echo "PREFLIGHT FAIL: no env $BASE/env"; exit 1; }

# preflight: GPU, Vulkan (the sim renders with Vulkan), imports, launcher
nvidia-smi --query-gpu=name,driver_version,memory.total --format=csv || { echo "PREFLIGHT FAIL: no GPU"; exit 1; }
head -2 /etc/os-release; ldd --version | head -1
ls /usr/share/vulkan/icd.d /etc/vulkan/icd.d 2>/dev/null | grep -i nvidia || echo "WARNING: no NVIDIA Vulkan ICD found; the sim may not start"
python -c "import projectairsim, commentjson, cv2, numpy, yaml, PIL, torch; assert torch.cuda.is_available()" \
    || { echo "PREFLIGHT FAIL: python imports or torch has no CUDA"; exit 1; }
LAUNCHER=$(find "$AIRSIM/envs/CityEnviron" -maxdepth 2 -name '*.sh' | head -1)
[ -n "$LAUNCHER" ] || { echo "PREFLIGHT FAIL: no CityEnviron launcher under $AIRSIM/envs"; exit 1; }
echo "[$(date -Is)] job=${SLURM_JOB_ID:-local} host=$(hostname) commit=$(git -C "$REPO" rev-parse --short HEAD) cmd: $CMD"

# start the simulator headless
python "$REPO/hpc/capability/make_configs.py" --src "$AIRSIM/ProjectAirSim/client/python/example_user_scripts/sim_config" \
    --out "$PP_SIM_CONFIGS" || { echo "make_configs.py FAILED"; exit 1; }
cd "$(dirname "$LAUNCHER")"
"$LAUNCHER" -RenderOffScreen -nosound > "$WORK/sim.log" 2>&1 &
SIM_PID=$!
trap 'kill $SIM_PID 2>/dev/null' EXIT
sleep 60
pgrep -fa 'Linux-Shipping' > /dev/null || { echo "SIM NOT RUNNING after 60 s; last lines of $WORK/sim.log:"; tail -30 "$WORK/sim.log"; exit 1; }

# run
cd "$REPO"
eval "$CMD"
rc=$?
echo "[$(date -Is)] exit code: $rc"
exit $rc
