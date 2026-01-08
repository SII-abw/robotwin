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


# export CUDA_VISIBLE_DEVICES=${gpu_id}

# TODO: change number data produced in task_config/demo_randomized.yml
# TODO: change number data produced in collect_data.py: for episode_idx in range(st_idx, args["episode_num"]):
PYTHONWARNINGS=ignore::UserWarning \
python script/collect_data.py $task_name $task_config

# place_mouse_pad
# place_object_stand 0.9
# PLACE_OBJECT_SCALE 0.7
# move_stapler_pad 0.7
# bash collect_data.sh place_mouse_pad demo_randomized 0
# bash collect_data.sh stamp_seal demo_randomized 0 > output.log 2>&1
# adjust_bottle place_playingcards_basket move_can_pot