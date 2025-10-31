#!/bin/bash

task_name=${1}
task_config=${2}
gpu_id=${3}

./script/.update_path.sh > /dev/null 2>&1

# echo "[collect] BEGIN .update_path.sh output ↓↓↓"
# set -x
# ./script/.update_path.sh
# code=$?
# set +x
# echo "[collect] END .update_path.sh output ↑↑↑ (exit code=$code)"


echo "hello"
export CUDA_VISIBLE_DEVICES=${gpu_id}

PYTHONWARNINGS=ignore::UserWarning \
python script/collect_data.py $task_name $task_config

# place_object_stand 0.9
# PLACE_OBJECT_SCALE 0.7
# move_stapler_pad 0.7
# bash collect_data.sh place_object_stand demo_randomized 0
# adjust_bottle