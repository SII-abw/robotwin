

CLICK_AND_PLACE_BELL= {
  "task_name": "CLICK_AND_PLACE_BELL",
  "task_description": "First, click the bell's top center on the table. Then, use the left arm to grasp the bell, lift it, move it, and place it onto the plate.",
  "current_code": "\n                class gpt_click_and_place_bell(click_bell, place_bell_plate):\n                    def play_once(self):\n                        pass\n                ",
  "actor_list": {
    "self.bell": {"name": "bell", "description": "The bell that needs to be clicked and then placed on the plate.", "modelname": "050_bell"},
    "self.plate": {"name": "plate", "description": "The plate where the bell should be placed.", "modelname": "003_plate"}
  },
  "from_task": ["CLICK_BELL", "PLACE_BELL_PLATE"]
}
SHAKE_BOTTLES_AND_CLEAR_DESK= {
  "task_name": "SHAKE_BOTTLES_AND_CLEAR_DESK",
  "task_description": "Clear the desktop by picking up both bottles (bottle1, bottle2). After grasping each bottle, lift and shake it 3 times (like in shake_bottle). Then, move the bottle over the trash bin and release it. Repeat for the second bottle.",
  "current_code": "\n                class gpt_shake_bottles_and_clear_desk(shake_bottle, clear_desktop):\n                    def play_once(self):\n                        pass\n                ",
  "actor_list": {
    "self.bottle1": {"name": "bottle_1", "description": "The first bottle (on the left) to be shaken and discarded.", "modelname": "001_bottle"},
    "self.bottle2": {"name": "bottle_2", "description": "The second bottle (on the right) to be shaken and discarded.", "modelname": "001_bottle"},
    "self.trash_bin": {"name": "trash_bin", "description": "The trash bin where the shaken bottles should be dropped.", "modelname": "063_tabletrashbin"}
  },
  "from_task": ["SHAKE_BOTTLE", "CLEAR_DESKTOP"]
}
PLACE_CAN_BESIDE_POT_AND_LIFT_POT= {
  "task_name": "PLACE_CAN_BESIDE_POT_AND_LIFT_POT",
  "task_description": "First, use one arm to pick up the can and move it to the target pose beside the pot. After placing the can, use both arms to grasp the pot at specified contact points and lift the pot by 0.15 meters.",
  "current_code": "\n                class gpt_place_can_beside_pot_and_lift_pot(move_can_pot, lift_pot):\n                    def play_once(self):\n                        pass\n                ",
  "actor_list": {
    "self.can": {"name": "can", "description": "The can that needs to be moved to the pot.", "modelname": "105_sauce-can"},
    "self.pot": {"name": "pot", "description": "The pot, first acting as a reference, then to be lifted.", "modelname": "060_kitchenpot"},
    "self.target_pose": {"name": "target_pose", "description": "The target pose where the can should be placed beside the pot.", "modelname": None}
  },
  "from_task": ["MOVE_CAN_POT", "LIFT_POT"]
}
ORGANIZE_DESK_CUP_AND_MOUSE= {
  "task_name": "ORGANIZE_DESK_CUP_AND_MOUSE",
  "task_description": "Organize the desk. First, use the correct arm to pick up the empty cup and place it on the coaster. Then, use the correct arm to grasp the mouse and place it on its colored pad.",
  "current_code": "\n                class gpt_organize_desk_cup_and_mouse(place_empty_cup, place_mouse_pad):\n                    def play_once(self):\n                        pass\n                ",
  "actor_list": {
    "self.cup": {"name": "cup", "description": "The empty cup to be placed on the coaster.", "modelname": "021_cup"},
    "self.coaster": {"name": "coaster", "description": "The coaster for the cup.", "modelname": "019_coaster"},
    "self.mouse": {"name": "mouse", "description": "The mouse that needs to be placed on the pad.", "modelname": "047_mouse"},
    "self.target_pose": {"name": "target_pose", "description": "The target pose where the mouse should be placed on the pad.", "modelname": None}
  },
  "from_task": ["PLACE_EMPTY_CUP", "PLACE_MOUSE_PAD"]
}
PREPARE_MEAL_TRAY_AND_BASKET= {
  "task_name": "PREPARE_MEAL_TRAY_AND_BASKET",
  "task_description": "Prepare a meal. First, use dual arms to pick the hamburg (left) and frenchfries (right) and put them onto the tray. After that, pick up the bread(s) and put them in the breadbasket.",
  "current_code": "\n                class gpt_prepare_meal_tray_and_basket(place_burger_fries, place_bread_basket):\n                    def play_once(self):\n                        pass\n                ",
  "actor_list": {
    "self.hamburg": {"name": "hamburg", "description": "The hamburg that needs to be placed on the tray.", "modelname": "006_hamburg"},
    "self.frenchfries": {"name": "frenchfries", "description": "The french fries that needs to be placed on the tray.", "modelname": "005_french-fries"},
    "self.tray": {"name": "tray", "description": "The tray for the hamburg and french fries.", "modelname": "008_tray"},
    "self.bread[id]": {"name": "bread[id]", "description": "A list of breads that need to be placed in the basket.", "modelname": "075_bread"},
    "self.breadbasket": {"name": "breadbasket", "description": "The basket where the bread needs to be placed.", "modelname": "076_breadbasket"}
  },
  "from_task": ["PLACE_BURGER_FRIES", "PLACE_BREAD_BASKET"]
}

STACK_TWO_BOWLS_AND_PLATE_ONE= {
  "task_name": "STACK_TWO_BOWLS_AND_PLATE_ONE",
  "task_description": "First, stack the two bowls (bowl1, bowl2) on top of each other. Move bowl 1 to the target pose, then move bowl 2 above bowl 1. After stacking, pick up the container (which is a third bowl) and place it in the plate.",
  "current_code": "\n                class gpt_stack_two_bowls_and_plate_one(stack_bowls_two, place_container_plate):\n                    def play_once(self):\n                        pass\n                ",
  "actor_list": {
    "self.bowl1": {"name": "bowl1", "description": "The first bowl to be stacked.", "modelname": "002_bowl"},
    "self.bowl2": {"name": "bowl2", "description": "The second bowl to be stacked on bowl1.", "modelname": "002_bowl"},
    "self.bowl1_target_pose": {"name": "bowl1_target_pose", "description": "The target pose for the first bowl.", "modelname": None},
    "self.quat_of_target_pose": {"name": "quat_of_target_pose", "description": "The quaternion for the stacked bowls.", "modelname": None},
    "self.container": {"name": "container", "description": "The third bowl (container) that needs to be placed in the plate.", "modelname": "002_bowl"},
    "self.plate": {"name": "plate", "description": "The plate where the third bowl needs to be placed.", "modelname": "003_plate"}
  },
  "from_task": ["STACK_BOWLS_TWO", "PLACE_CONTAINER_PLATE"]
}
ORGANIZE_THREE_SHOES= {
  "task_name": "ORGANIZE_THREE_SHOES",
  "task_description": "Organize three shoes. First, pick up the single shoe and place it on the target block. Then, use left and right arms to pick up the other two shoes (left_shoe, right_shoe) simultaneously and put them down in the shoe box.",
  "current_code": "\n                class gpt_organize_three_shoes(place_shoe, place_dual_shoes):\n                    def play_once(self):\n                        pass\n                ",
  "actor_list": {
    "self.shoe": {"name": "shoe", "description": "The single shoe that needs to be placed on the target block.", "modelname": "041_shoe"},
    "self.target_block": {"name": "target_block", "description": "The target block for the single shoe.", "modelname": "sapien-block1"},
    "self.left_shoe": {"name": "left_shoe", "description": "The left shoe (of the pair) for the shoe box.", "modelname": "041_shoe"},
    "self.right_shoe": {"name": "right_shoe", "description": "The right shoe (of the pair) for the shoe box.", "modelname": "041_shoe"},
    "self.shoe_box": {"name": "shoe_box", "description": "The shoe box for the pair of shoes.", "modelname": "007_shoe-box"},
    "self.right_shoe_middle_pose": {"name": "right_shoe_middle_pose", "description": "The middle pose for the right arm to avoid collisions.", "modelname": None}
  },
  "from_task": ["PLACE_SHOE", "PLACE_DUAL_SHOES"]
}
SCAN_AND_WEIGH_OBJECT= {
  "task_name": "SCAN_AND_WEIGH_OBJECT",
  "task_description": "First, use one arm to pick the scanner and the other arm to pick the object, and use the scanner to scan the object. After scanning, do not open the grippers. Then, move the arm holding the object to place it on the scale.",
  "current_code": "\n                class gpt_scan_and_weigh_object(scan_object, place_object_scale):\n                    def play_once(self):\n                        pass\n                ",
  "actor_list": {
    "self.scanner": {"name": "scanner", "description": "The scanner that needs to be used.", "modelname": "024_scanner"},
    "self.object": {"name": "object", "description": "The object that needs to be scanned and then placed on the scale.", "modelname": "112_tea-box"},
    "self.left_object_target_pose": {"name": "left_object_target_pose", "description": "The target pose for the object during scanning (if grasped by left arm).", "modelname": None},
    "self.right_object_target_pose": {"name": "right_object_target_pose", "description": "The target pose for the object during scanning (if grasped by right arm).", "modelname": None},
    "self.scale": {"name": "scale", "description": "The scale where the object needs to be placed after scanning.", "modelname": "072_electronicscale"}
  },
  "from_task": ["SCAN_OBJECT", "PLACE_OBJECT_SCALE"]
}
BEAT_THEN_STACK_BLOCK= {
  "task_name": "BEAT_THEN_STACK_BLOCK",
  "task_description": "First, pick up the hammer and use it to beat 'self.block' (which acts as block1). After beating, put down the hammer. Then, treat 'self.block' as 'self.block1' and pick up 'self.block2' and stack it on top of 'self.block'.",
  "current_code": "\n                class gpt_beat_then_stack_block(beat_block_hammer, stack_blocks_two):\n                    def play_once(self):\n                        pass\n                ",
  "actor_list": {
    "self.hammer": {"name": "hammer", "description": "The hammer used to beat the block.", "modelname": "020_hammer"},
    "self.block": {"name": "block", "description": "The block that needs to be beaten by the hammer, and then stacked upon.", "modelname": "sapien-block1"},
    "self.block2": {"name": "block2", "description": "The second block to be stacked on top of the first (beaten) block.", "modelname": "sapien-block1"},
    "self.block1_target_pose": {"name": "block1_target_pose", "description": "The target pose for the first block (self.block) after stacking."}
  },
  "from_task": ["BEAT_BLOCK_HAMMER", "STACK_BLOCKS_TWO"]
}
ADJUST_AND_SHAKE_BOTTLE= {
  "task_name": "ADJUST_AND_SHAKE_BOTTLE",
  "task_description": "First, pick up the bottle and place it at its target pose (adjust_bottle). After placing it down, pick up the bottle *again* from this new location and perform the 3-shake motion (shake_bottle).",
  "current_code": "\n                class gpt_adjust_and_shake_bottle(adjust_bottle, shake_bottle):\n                    def play_once(self):\n                        pass\n                ",
  "actor_list": {
    "self.bottle": {"name": "bottle", "description": "The bottle to be adjusted and then shaken.", "modelname": "001_bottle"},
    "self.qpose_tag": {"name": "qpose_tag", "description": "A tag indicating which arm to use for the initial adjustment."},
    "self.left_target_pose": {"name": "left_target_pose", "description": "Target pose for adjustment if using left arm."},
    "self.right_target_pose": {"name": "right_target_pose", "description": "Target pose for adjustment if using right arm."}
  },
  "from_task": ["ADJUST_BOTTLE", "SHAKE_BOTTLE"]
}
SERVE_MEAL_TRAY_AND_DRINK= {
  "task_name": "SERVE_MEAL_TRAY_AND_DRINK",
  "task_description": "Serve a fast-food meal. First, use dual arms to pick the hamburg (left) and frenchfries (right) and put them onto the tray. Then, pick up the empty cup and place it on the coaster.",
  "current_code": "\n                class gpt_serve_meal_tray_and_drink(place_burger_fries, place_empty_cup):\n                    def play_once(self):\n                        pass\n                ",
  "actor_list": {
    "self.hamburg": {"name": "hamburg", "description": "The hamburg that needs to be placed on the tray.", "modelname": "006_hamburg"},
    "self.frenchfries": {"name": "frenchfries", "description": "The french fries that needs to be placed on the tray.", "modelname": "005_french-fries"},
    "self.tray": {"name": "tray", "description": "The tray for the hamburg and french fries.", "modelname": "008_tray"},
    "self.cup": {"name": "cup", "description": "The empty cup that needs to be placed on the coaster.", "modelname": "021_cup"},
    "self.coaster": {"name": "coaster", "description": "The coaster where the empty cup needs to be placed.", "modelname": "019_coaster"}
  },
  "from_task": ["PLACE_BURGER_FRIES", "PLACE_EMPTY_CUP"]
}
HANDOVER_AND_BEAT_BLOCK= {
  "task_name": "HANDOVER_AND_BEAT_BLOCK",
  "task_description": "First, use the left arm to grab the red box (self.box) and hand it over to the right arm, which places it on the blue target box (self.target_box). After the handover, pick up the hammer and beat the blue target box (self.target_box).",
  "current_code": "\n                class gpt_handover_and_beat_block(handover_block, beat_block_hammer):\n                    def play_once(self):\n                        pass\n                ",
  "actor_list": {
    "self.box": {"name": "box", "description": "The red long box that needs to be handed over.", "modelname": "sapien-block2"},
    "self.target_box": {"name": "target_box", "description": "The blue target box where the red box is placed, and which is then beaten.", "modelname": "sapien-block1"},
    "self.block_middle_pose": {"name": "block_middle_pose", "description": "The middle pose for the block handover.", "modelname": None},
    "self.hammer": {"name": "hammer", "description": "The hammer used to beat the target block.", "modelname": "020_hammer"}
  },
  "from_task": ["HANDOVER_BLOCK", "BEAT_BLOCK_HAMMER"]
}
STACK_THREE_AND_BEAT_TOP= {
  "task_name": "STACK_THREE_AND_BEAT_TOP",
  "task_description": "First, use the grippers to stack block1, block2, and block3 in order. After block3 is placed on top, pick up the hammer and beat the top block (self.block3).",
  "current_code": "\n                class gpt_stack_three_and_beat_top(stack_blocks_three, beat_block_hammer):\n                    def play_once(self):\n                        pass\n                ",
  "actor_list": {
    "self.block1": {"name": "block1", "description": "The first block to be stacked.", "modelname": "sapien-block1"},
    "self.block2": {"name": "block2", "description": "The second block to be stacked on top of the first block.", "modelname": "sapien-block1"},
    "self.block3": {"name": "block3", "description": "The third block to be stacked, and then beaten by the hammer.", "modelname": "sapien-block1"},
    "self.block1_target_pose": {"name": "block1_target_pose", "description": "The target pose for the first block."},
    "self.hammer": {"name": "hammer", "description": "The hammer used to beat the top block.", "modelname": "020_hammer"}
  },
  "from_task": ["STACK_BLOCKS_THREE", "BEAT_BLOCK_HAMMER"]
}
ORGANIZE_DRINKWARE= {
  "task_name": "ORGANIZE_DRINKWARE",
  "task_description": "Organize the drinkware. First, use the left arm to pick up the mug, hand it over to the right arm, and hang it onto the rack. Then, pick up the empty cup and place it on the coaster.",
  "current_code": "\n                class gpt_organize_drinkware(hanging_mug, place_empty_cup):\n                    def play_once(self):\n                        pass\n                ",
  "actor_list": {
    "self.mug": {"name": "mug", "description": "The mug that needs to be hung onto the rack.", "modelname": "039_mug"},
    "self.rack": {"name": "rack", "description": "The rack where the mug should be hung.", "modelname": "040_rack"},
    "self.middle_pos": {"name": "middle_pos", "description": "The middle position for the mug handover.", "modelname": None},
    "self.cup": {"name": "cup", "description": "The empty cup that needs to be placed on the coaster.", "modelname": "021_cup"},
    "self.coaster": {"name": "coaster", "description": "The coaster where the empty cup needs to be placed.", "modelname": "019_coaster"}
  },
  "from_task": ["HANGING_MUG", "PLACE_EMPTY_CUP"]
}
SETUP_PAYMENT_AREA= {
  "task_name": "SETUP_PAYMENT_AREA",
  "task_description": "Set up a point-of-sale area. First, pick up the phone and put it on the phone stand. Then, pick up the QR code sign and rotate it to face forward at its target pose.",
  "current_code": "\n                class gpt_setup_payment_area(place_phone_stand, rotate_qrcode):\n                    def play_once(self):\n                        pass\n                ",
  "actor_list": {
    "self.phone": {"name": "phone", "description": "The phone that needs to be placed on the stand.", "modelname": "077_phone"},
    "self.stand": {"name": "stand", "description": "The phone stand where the phone needs to be placed.", "modelname": "078_phonestand"},
    "self.qrcode": {"name": "qrcode", "description": "The QR code sign that needs to be rotated.", "modelname": "070_paymentsign"},
    "self.target_pose": {"name": "target_pose", "description": "The target pose where the QR code should be placed.", "modelname": None}
  },
  "from_task": ["PLACE_PHONE_STAND", "ROTATE_QRCODE"]
}
MORNING_ROUTINE= {
  "task_name": "MORNING_ROUTINE",
  "task_description": "Perform a morning routine. First, click the top button of the alarm clock. Then, pick up the pill bottle and place it onto the pad.",
  "current_code": "\n                class gpt_morning_routine(click_alarmclock, move_pillbottle_pad):\n                    def play_once(self):\n                        pass\n                ",
  "actor_list": {
    "self.alarm": {"name": "alarm", "description": "The alarm clock that needs to be clicked.", "modelname": "046_alarm-clock"},
    "self.pillbottle": {"name": "pillbottle", "description": "The pillbottle that needs to be moved to the pad.", "modelname": "080_pillbottle"},
    "self.pad": {"name": "pad", "description": "The pad where the pillbottle should be placed.", "modelname": "sapien-block1"}
  },
  "from_task": ["CLICK_ALARMCLOCK", "MOVE_PILLBOTTLE_PAD"]
}

GRAB_ROLLER_AND_WEIGH_IT= {
  "task_name": "GRAB_ROLLER_AND_WEIGH_IT",
  "task_description": "First, use both arms to grab the roller and lift it up by 0.15 meters. After lifting, place the roller on the electronic scale.",
  "current_code": "\n                class gpt_grab_roller_and_weigh_it(grab_roller, place_object_scale):\n                    def play_once(self):\n                        pass\n                ",
  "actor_list": {
    "self.roller": {"name": "roller", "description": "The roller that needs to be grabbed and then weighed.", "modelname": "102_roller"},
    "self.scale": {"name": "scale", "description": "The scale where the roller (object) needs to be placed.", "modelname": "072_electronicscale"}
  },
  "from_task": ["GRAB_ROLLER", "PLACE_OBJECT_SCALE"]
}

PLACE_TOYCAR_AND_BELL_ON_PLATE= {
  "task_name": "PLACE_TOYCAR_AND_BELL_ON_PLATE",
  "task_description": "First, use the left arm to grasp the toycar and place it onto the plate. Then, use the left arm again to grasp the bell and place it onto the same plate.",
  "current_code": "\n                class gpt_place_toycar_and_bell_on_plate(place_toycar_plate, place_bell_plate):\n                    def play_once(self):\n                        pass\n                ",
  "actor_list": {
    "self.toycar": {"name": "toycar", "description": "The toy car that needs to be placed.", "modelname": "057_toycar"},
    "self.bell": {"name": "bell", "description": "The bell that needs to be picked up and placed.", "modelname": "050_bell"},
    "self.plate": {"name": "plate", "description": "The plate where both the toy car and the bell should be placed.", "modelname": "003_plate"}
  },
  "from_task": ["PLACE_TOYCAR_PLATE", "PLACE_BELL_PLATE"]
}
PLACE_SEAL_AND_PILLBOTTLE= {
  "task_name": "PLACE_SEAL_AND_PILLBOTTLE",
  "task_description": "Organize items on blocks. First, use one arm to pick the stamp seal and place it on its target block. Then, use one arm to pick the pillbottle and place it onto its pad.",
  "current_code": "\n                class gpt_place_seal_and_pillbottle(stamp_seal, move_pillbottle_pad):\n                    def play_once(self):\n                        pass\n                ",
  "actor_list": {
    "self.seal": {"name": "seal", "description": "The seal that needs to be placed on the target block.", "modelname": "100_seal"},
    "self.target_pose": {"name": "target_pose", "description": "The target pose where the seal should be placed.", "modelname": None},
    "self.pillbottle": {"name": "pillbottle", "description": "The pillbottle that needs to be moved to the pad.", "modelname": "080_pillbottle"},
    "self.pad": {"name": "pad", "description": "The pad where the pillbottle should be placed.", "modelname": "sapien-block1"}
  },
  "from_task": ["STAMP_SEAL", "MOVE_PILLBOTTLE_PAD"]
}
FULL_TRASH_CLEANUP= {
  "task_name": "FULL_TRASH_CLEANUP",
  "task_description": "Perform a full trash cleanup. First, grab the small desk bin (deskbin) and pour its contents into the big bin. Then, pick up the two bottles (bottle1, bottle2) and drop them into the table trash bin (trash_bin).",
  "current_code": "\n                class gpt_full_trash_cleanup(dump_bin_bigbin, clear_desktop):\n                    def play_once(self):\n                        pass\n                ",
  "actor_list": {
    "self.deskbin": {"name": "deskbin", "description": "The small bin that needs to be dumped into the big bin.", "modelname": "005_desk-bin"},
    "self.pour_actions": {"name": "pour_actions", "description": "The actions for pouring into the big bin.", "modelname": None},
    "self.middle_pose": {"name": "middle_pose", "description": "The middle pose for the deskbin.", "modelname": None},
    "self.bottle1": {"name": "bottle_1", "description": "The first bottle to be discarded.", "modelname": "001_bottle"},
    "self.bottle2": {"name": "bottle_2", "description": "The second bottle to be discarded.", "modelname": "001_bottle"},
    "self.trash_bin": {"name": "trash_bin", "description": "The trash bin for the bottles.", "modelname": "063_tabletrashbin"}
  },
  "from_task": ["DUMP_BIN_BIGBIN", "CLEAR_DESKTOP"]
}
TIDY_AND_DISPLAY_SIGNS={
  "task_name": "TIDY_AND_DISPLAY_SIGNS",
  "task_description": "First, pick up the playing cards and move them horizontally to the side, then release. After, pick up the QR code sign and rotate it to face forward at its target pose.",
  "current_code": "\n                class gpt_tidy_and_display_signs(move_playingcard_away, rotate_qrcode):\n                    def play_once(self):\n                        pass\n                ",
  "actor_list": {
    "self.playingcards": {"name": "playingcards", "description": "The playing cards that need to be moved away.", "modelname": "081_playingcards"},
    "self.qrcode": {"name": "qrcode", "description": "The QR code sign that needs to be rotated.", "modelname": "070_paymentsign"},
    "self.target_pose": {"name": "target_pose", "description": "The target pose where the QR code should be placed.", "modelname": None}
  },
  "from_task": ["MOVE_PLAYINGCARD_AWAY", "ROTATE_QRCODE"]
}
SORTING_RECYCLING= {
  "task_name": "SORTING_RECYCLING",
  "task_description": "Sort recycling. First, use dual arms to pick up two cans (object1, object2) and place them into the plastic box. Then, pick up the small desk bin (deskbin) and dump its contents into the big bin.",
  "current_code": "\n                class gpt_sorting_recycling(place_cans_plasticbox, dump_bin_bigbin):\n                    def play_once(self):\n                        pass\n                ",
  "actor_list": {
    "self.object1": {"name": "object1", "description": "The first can for the plastic box.", "modelname": "071_can"},
    "self.object2": {"name": "object2", "description": "The second can for the plastic box.", "modelname": "071_can"},
    "self.plasticbox": {"name": "plasticbox", "description": "The plastic box where the cans need to be placed.", "modelname": "062_plasticbox"},
    "self.deskbin": {"name": "deskbin", "description": "The small bin that needs to be dumped.", "modelname": "005_desk-bin"},
    "self.pour_actions": {"name": "pour_actions", "description": "The actions for pouring into the big bin.", "modelname": None},
    "self.middle_pose": {"name": "middle_pose", "description": "The middle pose for the deskbin handover.", "modelname": None}
  },
  "from_task": ["PLACE_CANS_PLASTICBOX", "DUMP_BIN_BIGBIN"]
}
SETUP_DESK_FAN_AND_MOUSE= {
  "task_name": "SETUP_DESK_FAN_AND_MOUSE",
  "task_description": "Set up desk items. First, grab the fan and place it on its colored pad (target pose), aligning its front. Then, grab the mouse and place it on its own target pose, also aligning its front.",
  "current_code": "\n                class gpt_setup_desk_fan_and_mouse(place_fan, place_mouse_pad):\n                    def play_once(self):\n                        pass\n                ",
  "actor_list": {
    "self.fan": {"name": "fan", "description": "The fan that needs to be placed on the pad.", "modelname": "099_fan"},
    "self.target_pose": {"name": "target_pose", "description": "The target pose for the fan. Note: The mouse task also has a 'target_pose', ensure they are distinct in implementation.", "modelname": None},
    "self.mouse": {"name": "mouse", "description": "The mouse that needs to be placed on the pad.", "modelname": "047_mouse"}
  },
  "from_task": ["PLACE_FAN", "PLACE_MOUSE_PAD"]
}
PICNIC_PREP= {
  "task_name": "PICNIC_PREP",
  "task_description": "Prepare for a picnic. First, use two arms to simultaneously grab two breads and put them in the breadbasket. Then, use both arms to simultaneously pick up two bottles (bottle1, bottle2) and move them to their front target locations.",
  "current_code": "\n                class gpt_picnic_prep(place_bread_basket, pick_dual_bottles_easy):\n                    def play_once(self):\n                        pass\n                ",
  "actor_list": {
    "self.bread[id]": {"name": "bread[id]", "description": "A list of breads (assumed 2) to be placed in the basket.", "modelname": "075_bread"},
    "self.breadbasket": {"name": "breadbasket", "description": "The basket where the bread needs to be placed.", "modelname": "076_breadbasket"},
    "self.bottle1": {"name": "bottle1", "description": "The first bottle to be picked up.", "modelname": "001_bottle"},
    "self.bottle2": {"name": "bottle2", "description": "The second bottle to be picked up.", "modelname": "001_bottle"},
    "self.left_target_pose": {"name": "left_target_pose", "description": "The target pose for bottle1.", "modelname": None},
    "self.right_target_pose": {"name": "right_target_pose", "description": "The target pose for bottle2.", "modelname": None}
  },
  "from_task": ["PLACE_BREAD_BASKET", "PICK_DUAL_BOTTLES_EASY"]
}
SCAN_PRODUCT_AND_SHOW_PRICE= {
  "task_name": "SCAN_PRODUCT_AND_SHOW_PRICE",
  "task_description": "Retail checkout process. First, use one arm to pick the scanner and the other to pick the tea-box (object), and scan it. Then, pick up the QR code payment sign and rotate it to face forward.",
  "current_code": "\n                class gpt_scan_product_and_show_price(scan_object, rotate_qrcode):\n                    def play_once(self):\n                        pass\n                ",
  "actor_list": {
    "self.scanner": {"name": "scanner", "description": "The scanner that needs to be used.", "modelname": "024_scanner"},
    "self.object": {"name": "object", "description": "The tea-box object that needs to be scanned.", "modelname": "112_tea-box"},
    "self.left_object_target_pose": {"name": "left_object_target_pose", "description": "The target pose for the object during scanning.", "modelname": None},
    "self.right_object_target_pose": {"name": "right_object_target_pose", "description": "The target pose for the object during scanning.", "modelname": None},
    "self.qrcode": {"name": "qrcode", "description": "The QR code sign that needs to be rotated.", "modelname": "070_paymentsign"},
    "self.target_pose": {"name": "target_pose", "description": "The target pose where the QR code should be placed.", "modelname": None}
  },
  "from_task": ["SCAN_OBJECT", "ROTATE_QRCODE"]
}
STACK_AND_HANDOVER_BLOCKS= {
  "task_name": "STACK_AND_HANDOVER_BLOCKS",
  "task_description": "First, use the grippers to pick up block1 and place it, then stack block2 on top. After stacking, pick up the red box (self.box), hand it over to the other arm, and place it on the blue target box (self.target_box).",
  "current_code": "\n                class gpt_stack_and_handover_blocks(stack_blocks_two, handover_block):\n                    def play_once(self):\n                        pass\n                ",
  "actor_list": {
    "self.block1": {"name": "block1", "description": "The first block to be stacked.", "modelname": "sapien-block1"},
    "self.block2": {"name": "block2", "description": "The second block to be stacked on top of the first block.", "modelname": "sapien-block1"},
    "self.block1_target_pose": {"name": "block1_target_pose", "description": "The target pose for the first block."},
    "self.box": {"name": "box", "description": "The red long box that needs to be handed over.", "modelname": "sapien-block2"},
    "self.target_box": {"name": "target_box", "description": "The blue target box where the red box needs to be placed.", "modelname": "sapien-block1"},
    "self.block_middle_pose": {"name": "block_middle_pose", "description": "The middle pose for the block handover.", "modelname": None}
  },
  "from_task": ["STACK_BLOCKS_TWO", "HANDOVER_BLOCK"]
}
PLACE_OBJECTS_SIDE_BY_SIDE= {
  "task_name": "PLACE_OBJECTS_SIDE_BY_SIDE",
  "task_description": "Place two objects relative to a third. First, place 'self.object1' to the left of 'self.target_object'. Then, place 'self.object2' to the right of the *same* 'self.target_object'.",
  "current_code": "\n                class gpt_place_objects_side_by_side(place_a2b_left, place_a2b_right):\n                    def play_once(self):\n                        pass\n                ",
  "actor_list": {
    "self.object1": {"name": "object1", "description": "The first object, to be placed on the left.", "modelname": "071_can"},
    "self.object2": {"name": "object2", "description": "The second object, to be placed on the right.", "modelname": "080_pillbottle"},
    "self.target_object": {"name": "target_object", "description": "The target object used as a reference for placement.", "modelname": "sapien-block1"}
  },
  "from_task": ["PLACE_A2B_LEFT", "PLACE_A2B_RIGHT"]
}
HANDOVER_MIC_AND_CLICK_BELL= {
  "task_name": "HANDOVER_MIC_AND_CLICK_BELL",
  "task_description": "First, use one arm to grasp the microphone on the table and handover it to the other arm. After the handover, use a free arm to click the bell's top center.",
  "current_code": "\n                class gpt_handover_mic_and_click_bell(handover_mic, click_bell):\n                    def play_once(self):\n                        pass\n                ",
  "actor_list": {
    "self.microphone": {"name": "microphone", "description": "The microphone that needs to be handed over.", "modelname": "018_microphone"},
    "self.handover_middle_pose": {"name": "handover_middle_pose", "description": "The middle pose for the handover arm.", "modelname": None},
    "self.bell": {"name": "bell", "description": "The bell that needs to be clicked after the handover.", "modelname": "050_bell"}
  },
  "from_task": ["HANDOVER_MIC", "CLICK_BELL"]
}
# --- Auto-generated tasks added on 2025-11-17 19:26:59.065407 ---#


ADJUST_BOTTLE_115_PERFUME = {
    "task_name": "adjust_bottle_115_perfume",
    "task_description": "Adjust the position of a perfume bottle based on its initial orientation. If the bottle has a specific quaternion pose (qpose_tag=1), use the right arm to move it to the right target pose; otherwise, use the left arm to move it to the left target pose. The task involves grasping the bottle, lifting it, and placing it at the designated target location.",
    "current_code": '''
        class adjust_bottle_115_perfume(Base_Task):
            def setup_demo(self, **kwags):
                super()._init_task_env_(**kwags)

            def load_actors(self):
                self.qpose_tag = np.random.randint(0, 2)
                qposes = [[0.707, 0.0, 0.0, -0.707], [0.707, 0.0, 0.0, 0.707]]
                xlims = [[-0.12, -0.08], [0.08, 0.12]]

                self.model_id = np.random.choice([13, 16])

                self.bottle = rand_create_actor(
                    self,
                    xlim=xlims[self.qpose_tag],
                    ylim=[-0.13, -0.08],
                    zlim=[0.752],
                    rotate_rand=True,
                    qpos=qposes[self.qpose_tag],
                    modelname="115_perfume",
                    convex=True,
                    rotate_lim=(0, 0, 0.4),
                    model_id=0,
                )
                self.delay(4)
                self.add_prohibit_area(self.bottle, padding=0.15)
                self.left_target_pose = [-0.25, -0.12, 0.95, 0, 1, 0, 0]
                self.right_target_pose = [0.25, -0.12, 0.95, 0, 1, 0, 0]

            def play_once(self):
                arm_tag = ArmTag("right" if self.qpose_tag == 1 else "left")
                target_pose = (self.right_target_pose if self.qpose_tag == 1 else self.left_target_pose)

                self.move(self.grasp_actor(self.bottle, arm_tag=arm_tag, pre_grasp_dis=0.1))
                self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.1, move_axis="arm"))
                self.move(
                    self.place_actor(
                        self.bottle,
                        target_pose=target_pose,
                        arm_tag=arm_tag,
                        functional_point_id=0,
                        pre_dis=0.0,
                        is_open=False,
                    ))

                self.info["info"] = {
                    "{A}": f"001_bottle/base{self.model_id}",
                    "{a}": str(arm_tag),
                }
                return self.info

            def check_success(self):
                target_hight = 0.9
                bottle_pose = self.bottle.get_functional_point(0)
                return ((self.qpose_tag == 0 and bottle_pose[0] < -0.15) or
                        (self.qpose_tag == 1 and bottle_pose[0] > 0.15)) and bottle_pose[2] > target_hight
    ''',
    "actor_list": {
        "self.bottle": {
            "name": "bottle",
            "description": "The perfume bottle that needs to be adjusted and moved to a target pose based on its initial orientation.",
            "modelname": "115_perfume"
        },
        "self.left_target_pose": {
            "name": "left_target_pose",
            "description": "The target pose for placing the bottle when using the left arm.",
            "modelname": None
        },
        "self.right_target_pose": {
            "name": "right_target_pose",
            "description": "The target pose for placing the bottle when using the right arm.",
            "modelname": None
        }
    }
}


MOVE_CAN_POT_001_BOTTLE = {
    "task_name": "move_can_pot_001_bottle",
    "task_description": "Move the bottle to a target pose beside the pot using the appropriate arm based on the bottle's position, then verify the placement success.",
    "current_code": '''
        class move_can_pot_001_bottle(Base_Task):
            def setup_demo(self, is_test=False, **kwargs):
                super()._init_task_env_(**kwargs)

            def load_actors(self):
                self.pot = rand_create_sapien_urdf_obj(
                    scene=self,
                    modelname="060_kitchenpot",
                    modelid=self.pot_id,
                    xlim=[0.0, 0.0],
                    ylim=[0.0, 0.0],
                    rotate_rand=True,
                    rotate_lim=[0, 0, np.pi / 8],
                    qpos=[0, 0, 0, 1],
                )
                self.bottle = create_actor(
                    scene=self,
                    pose=rand_pos,
                    modelname="001_bottle",
                    convex=True,
                    model_id=0,
                )
                self.arm_tag = ArmTag("right" if self.bottle.get_pose().p[0] > 0 else "left")
                self.target_pose = sapien.Pose(
                    [
                        pot_pose.p[0] - 0.18 if self.arm_tag == "left" else pot_pose.p[0] + 0.18,
                        pot_pose.p[1],
                        0.741 + self.table_z_bias,
                    ],
                    pot_pose.q,
                )

            def play_once(self):
                arm_tag = self.arm_tag
                self.move(self.grasp_actor(self.bottle, arm_tag=arm_tag, pre_grasp_dis=0.05))
                self.move(self.move_by_displacement(arm_tag, y=-0.1, z=0.1))
                self.move(self.place_actor(
                    self.bottle,
                    target_pose=self.target_pose,
                    arm_tag=arm_tag,
                    pre_dis=0.05,
                    dis=0.0,
                ))
                return self.info

            def check_success(self):
                pot_pose = self.pot.get_pose().p
                can_pose = self.bottle.get_pose().p
                can_pose_rpy = t3d.euler.quat2euler(self.bottle.get_pose().q)
                x_rotate = can_pose_rpy[0] * 180 / np.pi
                y_rotate = can_pose_rpy[1] * 180 / np.pi
                eps = [0.2, 0.035, 15, 15]
                dis = (pot_pose[0] - can_pose[0] if self.arm_tag == "left" else can_pose[0] - pot_pose[0])
                check = True if dis > 0 else False
                return (np.all([
                    abs(dis),
                    np.abs(pot_pose[1] - can_pose[1]),
                    abs(x_rotate - 90),
                    abs(y_rotate),
                ] < eps) and check and can_pose[2] <= self.orig_z + 0.001 and self.robot.is_left_gripper_open()
                        and self.robot.is_right_gripper_open())
    ''',
    "actor_list": {
        "self.pot": {
            "name": "pot",
            "description": "The pot used as a reference for placing the bottle.",
            "modelname": "060_kitchenpot"
        },
        "self.bottle": {
            "name": "bottle",
            "description": "The bottle that needs to be moved to the target pose beside the pot.",
            "modelname": "001_bottle"
        },
        "self.target_pose": {
            "name": "target_pose",
            "description": "The target pose where the bottle should be placed beside the pot.",
            "modelname": None
        },
        "self.arm_tag": {
            "name": "arm_tag",
            "description": "The arm tag indicating which arm to use for manipulation.",
            "modelname": None
        }
    }
}


MOVE_CAN_POT_068_BOXDRINK = {
    "task_name": "move_can_pot_068_boxdrink",
    "task_description": "Move the boxdrink to a target pose beside the pot using the appropriate arm based on the boxdrink's position, then verify the placement success.",
    "current_code": '''
        class move_can_pot_068_boxdrink(Base_Task):
            def setup_demo(self, is_test=False, **kwargs):
                super()._init_task_env_(**kwargs)

            def load_actors(self):
                self.pot = rand_create_sapien_urdf_obj(
                    scene=self,
                    modelname="060_kitchenpot",
                    modelid=self.pot_id,
                    xlim=[0.0, 0.0],
                    ylim=[0.0, 0.0],
                    rotate_rand=True,
                    rotate_lim=[0, 0, np.pi / 8],
                    qpos=[0, 0, 0, 1],
                )
                self.boxdrink = create_actor(
                    scene=self,
                    pose=rand_pos,
                    modelname="068_boxdrink",
                    convex=True,
                    model_id=0,
                )
                self.arm_tag = ArmTag("right" if self.boxdrink.get_pose().p[0] > 0 else "left")
                self.target_pose = sapien.Pose(
                    [
                        pot_pose.p[0] - 0.18 if self.arm_tag == "left" else pot_pose.p[0] + 0.18,
                        pot_pose.p[1],
                        0.741 + self.table_z_bias,
                    ],
                    pot_pose.q,
                )

            def play_once(self):
                arm_tag = self.arm_tag
                self.move(self.grasp_actor(self.boxdrink, arm_tag=arm_tag, pre_grasp_dis=0.05))
                self.move(self.move_by_displacement(arm_tag, y=-0.1, z=0.1))
                self.move(self.place_actor(
                    self.boxdrink,
                    target_pose=self.target_pose,
                    arm_tag=arm_tag,
                    pre_dis=0.05,
                    dis=0.0,
                ))
                return self.info

            def check_success(self):
                pot_pose = self.pot.get_pose().p
                can_pose = self.boxdrink.get_pose().p
                can_pose_rpy = t3d.euler.quat2euler(self.boxdrink.get_pose().q)
                x_rotate = can_pose_rpy[0] * 180 / np.pi
                y_rotate = can_pose_rpy[1] * 180 / np.pi
                eps = [0.2, 0.035, 15, 15]
                dis = (pot_pose[0] - can_pose[0] if self.arm_tag == "left" else can_pose[0] - pot_pose[0])
                check = True if dis > 0 else False
                return (np.all([
                    abs(dis),
                    np.abs(pot_pose[1] - can_pose[1]),
                    abs(x_rotate - 90),
                    abs(y_rotate),
                ] < eps) and check and can_pose[2] <= self.orig_z + 0.001 and self.robot.is_left_gripper_open()
                        and self.robot.is_right_gripper_open())
    ''',
    "actor_list": {
        "self.pot": {
            "name": "pot",
            "description": "The kitchen pot that serves as a reference for placing the boxdrink.",
            "modelname": "060_kitchenpot"
        },
        "self.boxdrink": {
            "name": "boxdrink",
            "description": "The boxdrink that needs to be moved to the target pose beside the pot.",
            "modelname": "068_boxdrink"
        },
        "self.target_pose": {
            "name": "target_pose",
            "description": "The target pose where the boxdrink should be placed beside the pot.",
            "modelname": None
        },
        "self.arm_tag": {
            "name": "arm_tag",
            "description": "The arm tag indicating which arm to use for manipulation based on the boxdrink's position.",
            "modelname": None
        }
    }
}


MOVE_CAN_POT_071_CAN = {
    "task_name": "move_can_pot_071_can",
    "task_description": "Move a can to a target pose beside a pot using the appropriate arm based on the can's position, then verify the placement success.",
    "current_code": '''
        class move_can_pot_071_can(Base_Task):
            def setup_demo(self, is_test=False, **kwargs):
                super()._init_task_env_(**kwargs)

            def load_actors(self):
                self.pot = rand_create_sapien_urdf_obj(
                    scene=self,
                    modelname="060_kitchenpot",
                    modelid=self.pot_id,
                    xlim=[0.0, 0.0],
                    ylim=[0.0, 0.0],
                    rotate_rand=True,
                    rotate_lim=[0, 0, np.pi / 8],
                    qpos=[0, 0, 0, 1],
                )
                self.can = create_actor(
                    scene=self,
                    pose=rand_pos,
                    modelname="071_can",
                    convex=True,
                    model_id=0,
                )
                self.arm_tag = ArmTag("right" if self.can.get_pose().p[0] > 0 else "left")
                self.target_pose = sapien.Pose(
                    [
                        pot_pose.p[0] - 0.18 if self.arm_tag == "left" else pot_pose.p[0] + 0.18,
                        pot_pose.p[1],
                        0.741 + self.table_z_bias,
                    ],
                    pot_pose.q,
                )

            def play_once(self):
                arm_tag = self.arm_tag
                self.move(self.grasp_actor(self.can, arm_tag=arm_tag, pre_grasp_dis=0.05))
                self.move(self.move_by_displacement(arm_tag, y=-0.1, z=0.1))
                self.move(self.place_actor(
                    self.can,
                    target_pose=self.target_pose,
                    arm_tag=arm_tag,
                    pre_dis=0.05,
                    dis=0.0,
                ))
                return self.info

            def check_success(self):
                return (np.all([
                    abs(dis),
                    np.abs(pot_pose[1] - can_pose[1]),
                    abs(x_rotate - 90),
                    abs(y_rotate),
                ] < eps) and check and can_pose[2] <= self.orig_z + 0.001 and self.robot.is_left_gripper_open()
                        and self.robot.is_right_gripper_open())
    ''',
    "actor_list": {
        "self.pot": {
            "name": "pot",
            "description": "The pot that serves as a reference for placing the can.",
            "modelname": "060_kitchenpot"
        },
        "self.can": {
            "name": "can",
            "description": "The can that needs to be moved to the target pose beside the pot.",
            "modelname": "071_can"
        },
        "self.target_pose": {
            "name": "target_pose",
            "description": "The calculated pose where the can should be placed beside the pot.",
            "modelname": None
        },
        "self.arm_tag": {
            "name": "arm_tag",
            "description": "The arm (left or right) used to manipulate the can based on its position.",
            "modelname": None
        }
    }
}


MOVE_CAN_POT_115_PERFUME = {
    "task_name": "move_can_pot_115_perfume",
    "task_description": "Move the perfume can to a target pose beside the pot using the appropriate arm based on the can's position, then verify the placement success.",
    "current_code": '''
        class move_can_pot_115_perfume(Base_Task):
            def setup_demo(self, is_test=False, **kwargs):
                super()._init_task_env_(**kwargs)

            def load_actors(self):
                self.pot = rand_create_sapien_urdf_obj(
                    scene=self,
                    modelname="060_kitchenpot",
                    modelid=self.pot_id,
                    xlim=[0.0, 0.0],
                    ylim=[0.0, 0.0],
                    rotate_rand=True,
                    rotate_lim=[0, 0, np.pi / 8],
                    qpos=[0, 0, 0, 1],
                )
                self.perfume = create_actor(
                    scene=self,
                    pose=rand_pos,
                    modelname="115_perfume",
                    convex=True,
                    model_id=0,
                )
                self.arm_tag = ArmTag("right" if self.perfume.get_pose().p[0] > 0 else "left")
                self.target_pose = sapien.Pose(
                    [
                        pot_pose.p[0] - 0.18 if self.arm_tag == "left" else pot_pose.p[0] + 0.18,
                        pot_pose.p[1],
                        0.741 + self.table_z_bias,
                    ],
                    pot_pose.q,
                )

            def play_once(self):
                arm_tag = self.arm_tag
                self.move(self.grasp_actor(self.perfume, arm_tag=arm_tag, pre_grasp_dis=0.05))
                self.move(self.move_by_displacement(arm_tag, y=-0.1, z=0.1))
                self.move(self.place_actor(
                    self.perfume,
                    target_pose=self.target_pose,
                    arm_tag=arm_tag,
                    pre_dis=0.05,
                    dis=0.0,
                ))
                return self.info

            def check_success(self):
                pot_pose = self.pot.get_pose().p
                can_pose = self.perfume.get_pose().p
                can_pose_rpy = t3d.euler.quat2euler(self.perfume.get_pose().q)
                x_rotate = can_pose_rpy[0] * 180 / np.pi
                y_rotate = can_pose_rpy[1] * 180 / np.pi
                eps = [0.2, 0.035, 15, 15]
                dis = (pot_pose[0] - can_pose[0] if self.arm_tag == "left" else can_pose[0] - pot_pose[0])
                check = True if dis > 0 else False
                return (np.all([
                    abs(dis),
                    np.abs(pot_pose[1] - can_pose[1]),
                    abs(x_rotate - 90),
                    abs(y_rotate),
                ] < eps) and check and can_pose[2] <= self.orig_z + 0.001 and self.robot.is_left_gripper_open()
                        and self.robot.is_right_gripper_open())
    ''',
    "actor_list": {
        "self.pot": {
            "name": "pot",
            "description": "The kitchen pot that serves as a reference for placing the perfume can.",
            "modelname": "060_kitchenpot"
        },
        "self.perfume": {
            "name": "perfume",
            "description": "The perfume can that needs to be moved to the target pose beside the pot.",
            "modelname": "115_perfume"
        },
        "self.target_pose": {
            "name": "target_pose",
            "description": "The calculated target pose where the perfume can should be placed beside the pot.",
            "modelname": None
        },
        "self.arm_tag": {
            "name": "arm_tag",
            "description": "The arm selection tag ('left' or 'right') based on the perfume can's initial position.",
            "modelname": None
        }
    }
}


MOVE_PILLBOTTLE_PAD_001_BOTTLE = {
    "task_name": "move_pillbottle_pad_001_bottle",
    "task_description": "Move a pill bottle to a target location. First, grasp the pill bottle with the appropriate arm based on its position, lift it up, then place it at the target pose.",
    "current_code": '''
        class move_pillbottle_pad_001_bottle(Base_Task):
            def setup_demo(self, **kwags):
                super()._init_task_env_(**kwags)

            def load_actors(self):
                self.bottle = create_actor(
                    scene=self,
                    pose=rand_pos,
                    modelname="001_bottle",
                    convex=True,
                    model_id=0,
                )
                self.bottle.set_mass(0.05)
                self.target = create_box(
                    scene=self,
                    pose=target_rand_pose,
                    half_size=half_size,
                    color=(0, 0, 1),
                    name="box",
                    is_static=True,
                )

            def play_once(self):
                arm_tag = ArmTag("right" if self.bottle.get_pose().p[0] > 0 else "left")
                self.move(self.grasp_actor(self.bottle, arm_tag=arm_tag, pre_grasp_dis=0.06, gripper_pos=0))
                self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.05))
                target_pose = self.target.get_functional_point(1)
                self.move(self.place_actor(self.bottle, arm_tag=arm_tag, target_pose=target_pose, pre_dis=0.05, dis=0, functional_point_id=0, pre_dis_axis='fp'))
                return self.info

            def check_success(self):
                pillbottle_pos = self.bottle.get_pose().p
                target_pos = self.target.get_pose().p
                eps1 = 0.015
                return (np.all(abs(pillbottle_pos[:2] - target_pos[:2]) < np.array([eps1, eps1])) and np.abs(self.bottle.get_pose().p[2] - (0.741 + self.table_z_bias)) < 0.005 and self.robot.is_left_gripper_open() and self.robot.is_right_gripper_open())
    ''',
    "actor_list": {
        "self.bottle": {
            "name": "bottle",
            "description": "The pill bottle that needs to be moved to the target location.",
            "modelname": "001_bottle"
        },
        "self.target": {
            "name": "target",
            "description": "The target box where the pill bottle should be placed.",
            "modelname": None
        }
    }
}


MOVE_PILLBOTTLE_PAD_021_CUP = {
    "task_name": "move_pillbottle_pad_021_cup",
    "task_description": "Use one arm to pick up the pillbottle (represented by a cup model) and move it to the target location. First grasp the pillbottle, lift it up by 0.05 meters, then place it at the target pose.",
    "current_code": '''
        class move_pillbottle_pad_021_cup(Base_Task):
            def load_actors(self):
                self.cup = create_actor(scene=self, pose=rand_pos, modelname="021_cup", convex=True, model_id=0)
                self.target = create_box(scene=self, pose=target_rand_pose, half_size=[0.04, 0.04, 0.0005], color=(0, 0, 1), name="box", is_static=True)
            
            def play_once(self):
                arm_tag = ArmTag("right" if self.cup.get_pose().p[0] > 0 else "left")
                self.move(self.grasp_actor(self.cup, arm_tag=arm_tag, pre_grasp_dis=0.06, gripper_pos=0))
                self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.05))
                target_pose = self.target.get_functional_point(1)
                self.move(self.place_actor(self.cup, arm_tag=arm_tag, target_pose=target_pose, pre_dis=0.05, dis=0, functional_point_id=0, pre_dis_axis='fp'))
        ''',
    "actor_list": {
        "self.cup": {
            "name": "cup",
            "description": "The pillbottle represented by a cup model that needs to be moved to the target location.",
            "modelname": "021_cup"
        },
        "self.target": {
            "name": "target",
            "description": "The target location where the pillbottle should be placed.",
            "modelname": None
        }
    }
}


MOVE_PILLBOTTLE_PAD_115_PERFUME = {
    "task_name": "move_pillbottle_pad_115_perfume",
    "task_description": "Move the perfume bottle from its initial position to the target location. First, determine which arm to use based on the perfume's position (right arm if on right side, left otherwise). Then grasp the perfume bottle, lift it up by 0.05 meters, and place it at the target pose.",
    "current_code": '''
        class move_pillbottle_pad_115_perfume(Base_Task):
            def load_actors(self):
                self.perfume = create_actor(scene=self, pose=rand_pos, modelname="115_perfume", convex=True, model_id=0)
                self.perfume.set_mass(0.05)
                self.target = create_box(scene=self, pose=target_rand_pose, half_size=[0.04, 0.04, 0.0005], color=(0, 0, 1), name="box", is_static=True)
            
            def play_once(self):
                arm_tag = ArmTag("right" if self.perfume.get_pose().p[0] > 0 else "left")
                self.move(self.grasp_actor(self.perfume, arm_tag=arm_tag, pre_grasp_dis=0.06, gripper_pos=0))
                self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.05))
                target_pose = self.target.get_functional_point(1)
                self.move(self.place_actor(self.perfume, arm_tag=arm_tag, target_pose=target_pose, pre_dis=0.05, dis=0, functional_point_id=0, pre_dis_axis='fp'))
        ''',
    "actor_list": {
        "self.perfume": {
            "name": "perfume",
            "description": "The perfume bottle that needs to be moved to the target location.",
            "modelname": "115_perfume"
        },
        "self.target": {
            "name": "target",
            "description": "The target box where the perfume bottle should be placed.",
            "modelname": None
        },
        "self.pillbottle_id": {
            "name": "pillbottle_id",
            "description": "Randomly selected pillbottle ID from options 1-5.",
            "modelname": None
        }
    }
}


MOVE_PLAYINGCARD_AWAY_048_STAPLER = {
    "task_name": "move_playingcard_away_048_stapler",
    "task_description": "Move the stapler away from its initial position using the appropriate arm based on its location. If the stapler is on the right side, use the right arm to grasp and move it right; if on the left side, use the left arm to grasp and move it left. After moving, release the stapler by opening the gripper.",
    "current_code": '''
        class move_playingcard_away_048_stapler(Base_Task):
            def setup_demo(self, **kwags):
                super()._init_task_env_(**kwags)

            def load_actors(self):
                rand_pos = rand_pose(
                    xlim=[-0.1, 0.1],
                    ylim=[-0.2, 0.05],
                    qpos=[0.5, 0.5, 0.5, 0.5],
                    rotate_rand=True,
                    rotate_lim=[0, 3.14, 0],
                )
                while abs(rand_pos.p[0]) < 0.05:
                    rand_pos = rand_pose(
                        xlim=[-0.1, 0.1],
                        ylim=[-0.2, 0.05],
                        qpos=[0.5, 0.5, 0.5, 0.5],
                        rotate_rand=True,
                        rotate_lim=[0, 3.14, 0],
                    )

                self.playingcards_id = np.random.choice([0, 1, 2], 1)[0]
                self.stapler = create_actor(
                    scene=self,
                    pose=rand_pos,
                    modelname="048_stapler",
                    convex=True,
                    model_id=0,
                )

                self.prohibited_area.append([-100, -0.3, 100, 0.1])
                self.add_prohibit_area(self.stapler, padding=0.1)

                self.target_pose = self.stapler.get_pose()

            def play_once(self):
                arm_tag = ArmTag("right" if self.stapler.get_pose().p[0] > 0 else "left")
                self.move(self.grasp_actor(self.stapler, arm_tag=arm_tag, pre_grasp_dis=0.1, grasp_dis=0.01))
                self.move(self.move_by_displacement(arm_tag, x=0.3 if arm_tag == "right" else -0.3))
                self.move(self.open_gripper(arm_tag))
                self.info["info"] = {
                    "{A}": f"081_playingcards/base{self.playingcards_id}",
                    "{a}": str(arm_tag),
                }
                return self.info

            def check_success(self):
                playingcards_pose = self.stapler.get_pose().p
                edge_x = 0.23
                return (np.all(abs(playingcards_pose[0]) > abs(edge_x)) and self.robot.is_left_gripper_open()
                        and self.robot.is_right_gripper_open())
    ''',
    "actor_list": {
        "self.stapler": {
            "name": "stapler",
            "description": "The stapler that needs to be moved away from its initial position.",
            "modelname": "048_stapler"
        },
        "self.target_pose": {
            "name": "target_pose",
            "description": "The initial pose of the stapler, used as a reference point.",
            "modelname": None
        },
        "self.playingcards_id": {
            "name": "playingcards_id",
            "description": "Randomly selected ID for playing cards variant (0, 1, or 2).",
            "modelname": "081_playingcards"
        }
    }
}


MOVE_PLAYINGCARD_AWAY_057_TOYCAR = {
    "task_name": "move_playingcard_away_057_toycar",
    "task_description": "Move the playing card away from the toy car by grasping it with the appropriate arm based on its position, moving it horizontally away from the center, and releasing it. The task is successful when the playing card is moved beyond the edge boundaries and both grippers are open.",
    "current_code": '''
        class move_playingcard_away_057_toycar(Base_Task):
            def setup_demo(self, **kwags):
                super()._init_task_env_(**kwags)

            def load_actors(self):
                self.toycar = create_actor(
                    scene=self,
                    pose=rand_pos,
                    modelname="057_toycar",
                    convex=True,
                    model_id=0,
                )
                self.target_pose = self.toycar.get_pose()

            def play_once(self):
                arm_tag = ArmTag("right" if self.toycar.get_pose().p[0] > 0 else "left")
                self.move(self.grasp_actor(self.toycar, arm_tag=arm_tag, pre_grasp_dis=0.1, grasp_dis=0.01))
                self.move(self.move_by_displacement(arm_tag, x=0.3 if arm_tag == "right" else -0.3))
                self.move(self.open_gripper(arm_tag))
                self.info["info"] = {
                    "{A}": f"081_playingcards/base{self.playingcards_id}",
                    "{a}": str(arm_tag),
                }
                return self.info

            def check_success(self):
                playingcards_pose = self.toycar.get_pose().p
                edge_x = 0.23
                return (np.all(abs(playingcards_pose[0]) > abs(edge_x)) and self.robot.is_left_gripper_open()
                        and self.robot.is_right_gripper_open())
    ''',
    "actor_list": {
        "self.toycar": {
            "name": "toycar",
            "description": "The toy car that needs to be moved away from its initial position.",
            "modelname": "057_toycar"
        },
        "self.target_pose": {
            "name": "target_pose",
            "description": "The initial pose of the toy car, used as a reference point.",
            "modelname": None
        },
        "self.playingcards_id": {
            "name": "playingcards_id",
            "description": "The ID of the playing cards model variant (0, 1, or 2).",
            "modelname": "081_playingcards"
        }
    }
}


MOVE_PLAYINGCARD_AWAY_058_MARKPEN = {
    "task_name": "move_playingcard_away_058_markpen",
    "task_description": "Move the playing card away from the markpen by grasping it with the appropriate arm based on its position, moving it horizontally away from the center, and then releasing it.",
    "current_code": '''
        class move_playingcard_away_058_markpen(Base_Task):
            def setup_demo(self, **kwags):
                super()._init_task_env_(**kwags)

            def load_actors(self):
                self.markpen = create_actor(
                    scene=self,
                    pose=rand_pos,
                    modelname="058_markpen",
                    convex=True,
                    model_id=0,
                )
                self.target_pose = self.markpen.get_pose()

            def play_once(self):
                arm_tag = ArmTag("right" if self.markpen.get_pose().p[0] > 0 else "left")
                self.move(self.grasp_actor(self.markpen, arm_tag=arm_tag, pre_grasp_dis=0.1, grasp_dis=0.01))
                self.move(self.move_by_displacement(arm_tag, x=0.3 if arm_tag == "right" else -0.3))
                self.move(self.open_gripper(arm_tag))
                self.info["info"] = {
                    "{A}": f"081_playingcards/base{self.playingcards_id}",
                    "{a}": str(arm_tag),
                }
                return self.info

            def check_success(self):
                playingcards_pose = self.markpen.get_pose().p
                edge_x = 0.23
                return (np.all(abs(playingcards_pose[0]) > abs(edge_x)) and self.robot.is_left_gripper_open()
                        and self.robot.is_right_gripper_open())
    ''',
    "actor_list": {
        "self.markpen": {
            "name": "markpen",
            "description": "The markpen that is used as a reference for the playing card's initial position and is the object to be moved.",
            "modelname": "058_markpen"
        },
        "self.target_pose": {
            "name": "target_pose",
            "description": "The initial pose of the markpen, used as a reference point.",
            "modelname": None
        },
        "self.playingcards_id": {
            "name": "playingcards_id",
            "description": "The ID of the playing card model to be used (0, 1, or 2).",
            "modelname": "081_playingcards"
        }
    }
}


MOVE_PLAYINGCARD_AWAY_073_RUBIKSCUBE = {
    "task_name": "move_playingcard_away_073_rubikscube",
    "task_description": "Move the playing card away from the Rubik's cube by grasping the playing card with the appropriate arm based on its position, moving it horizontally away from the cube, and then releasing it.",
    "current_code": '''
        class move_playingcard_away_073_rubikscube(Base_Task):
            def setup_demo(self, **kwags):
                super()._init_task_env_(**kwags)

            def load_actors(self):
                self.rubikscube = create_actor(
                    scene=self,
                    pose=rand_pos,
                    modelname="073_rubikscube",
                    convex=True,
                    model_id=0,
                )
                self.target_pose = self.rubikscube.get_pose()

            def play_once(self):
                arm_tag = ArmTag("right" if self.rubikscube.get_pose().p[0] > 0 else "left")
                self.move(self.grasp_actor(self.rubikscube, arm_tag=arm_tag, pre_grasp_dis=0.1, grasp_dis=0.01))
                self.move(self.move_by_displacement(arm_tag, x=0.3 if arm_tag == "right" else -0.3))
                self.move(self.open_gripper(arm_tag))
                self.info["info"] = {
                    "{A}": f"081_playingcards/base{self.playingcards_id}",
                    "{a}": str(arm_tag),
                }
                return self.info

            def check_success(self):
                playingcards_pose = self.rubikscube.get_pose().p
                edge_x = 0.23
                return (np.all(abs(playingcards_pose[0]) > abs(edge_x)) and self.robot.is_left_gripper_open()
                        and self.robot.is_right_gripper_open())
    ''',
    "actor_list": {
        "self.rubikscube": {
            "name": "rubikscube",
            "description": "The Rubik's cube that serves as the object to be moved away.",
            "modelname": "073_rubikscube"
        },
        "self.target_pose": {
            "name": "target_pose",
            "description": "The target pose for the playing card movement, initially set to the Rubik's cube position.",
            "modelname": None
        }
    }
}


MOVE_PLAYINGCARD_AWAY_077_PHONE = {
    "task_name": "move_playingcard_away_077_phone",
    "task_description": "Move the playing card away from the phone by grasping the phone with the appropriate arm based on its position, moving it horizontally away from the center, and then releasing it.",
    "current_code": '''
        class move_playingcard_away_077_phone(Base_Task):
            def setup_demo(self, **kwags):
                super()._init_task_env_(**kwags)

            def load_actors(self):
                self.playingcards_id = np.random.choice([0, 1, 2], 1)[0]
                self.phone = create_actor(
                    scene=self,
                    pose=rand_pos,
                    modelname="077_phone",
                    convex=True,
                    model_id=0,
                )
                self.target_pose = self.phone.get_pose()

            def play_once(self):
                arm_tag = ArmTag("right" if self.phone.get_pose().p[0] > 0 else "left")
                self.move(self.grasp_actor(self.phone, arm_tag=arm_tag, pre_grasp_dis=0.1, grasp_dis=0.01))
                self.move(self.move_by_displacement(arm_tag, x=0.3 if arm_tag == "right" else -0.3))
                self.move(self.open_gripper(arm_tag))
                self.info["info"] = {
                    "{A}": f"081_playingcards/base{self.playingcards_id}",
                    "{a}": str(arm_tag),
                }
                return self.info

            def check_success(self):
                playingcards_pose = self.phone.get_pose().p
                edge_x = 0.23
                return (np.all(abs(playingcards_pose[0]) > abs(edge_x)) and self.robot.is_left_gripper_open()
                        and self.robot.is_right_gripper_open())
    ''',
    "actor_list": {
        "self.phone": {
            "name": "phone",
            "description": "The phone object that represents the playing card to be moved away.",
            "modelname": "077_phone"
        },
        "self.target_pose": {
            "name": "target_pose",
            "description": "The initial pose of the phone/playing card.",
            "modelname": None
        },
        "self.playingcards_id": {
            "name": "playingcards_id",
            "description": "Randomly selected ID for the playing card variant (0, 1, or 2).",
            "modelname": "081_playingcards"
        }
    }
}


MOVE_PLAYINGCARD_AWAY_079_REMOTECONTROL = {
    "task_name": "move_playingcard_away_079_remotecontrol",
    "task_description": "Move the remote control away from its initial position based on which side it's located. If on the right side, use right arm to grasp and move it right by 0.3 meters; if on the left side, use left arm to grasp and move it left by 0.3 meters. Then release the remote control.",
    "current_code": '''
        class move_playingcard_away_079_remotecontrol(Base_Task):
            def setup_demo(self, **kwags):
                super()._init_task_env_(**kwags)

            def load_actors(self):
                self.remotecontrol = create_actor(
                    scene=self,
                    pose=rand_pos,
                    modelname="079_remotecontrol",
                    convex=True,
                    model_id=0,
                )
                self.target_pose = self.remotecontrol.get_pose()

            def play_once(self):
                arm_tag = ArmTag("right" if self.remotecontrol.get_pose().p[0] > 0 else "left")
                self.move(self.grasp_actor(self.remotecontrol, arm_tag=arm_tag, pre_grasp_dis=0.1, grasp_dis=0.01))
                self.move(self.move_by_displacement(arm_tag, x=0.3 if arm_tag == "right" else -0.3))
                self.move(self.open_gripper(arm_tag))
                return self.info

            def check_success(self):
                playingcards_pose = self.remotecontrol.get_pose().p
                edge_x = 0.23
                return (np.all(abs(playingcards_pose[0]) > abs(edge_x)) and self.robot.is_left_gripper_open()
                        and self.robot.is_right_gripper_open())
    ''',
    "actor_list": {
        "self.remotecontrol": {
            "name": "remotecontrol",
            "description": "The remote control that needs to be moved away from its initial position.",
            "modelname": "079_remotecontrol"
        },
        "self.target_pose": {
            "name": "target_pose",
            "description": "The initial pose of the remote control used as reference.",
            "modelname": None
        }
    }
}


MOVE_STAPLER_PAD_052_DUMBBELL = {
    "task_name": "move_stapler_pad_052_dumbbell",
    "task_description": "Move a dumbbell to a colored pad. First, determine which arm to use based on the dumbbell's position (right arm if on positive x, left otherwise). Then grasp the dumbbell, lift it up, and place it on the target pad with alignment constraint.",
    "current_code": '''
        class move_stapler_pad_052_dumbbell(Base_Task):
            def load_actors(self):
                self.dumbbell = create_actor(scene=self, pose=rand_pos, modelname="052_dumbbell", convex=True, model_id=0)
                self.pad = create_box(scene=self.scene, pose=target_rand_pose, half_size=half_size, color=self.color_value, name="box")
                self.pad_pose = self.pad.get_pose().p.tolist() + [0.707, 0, 0, 0.707]
            
            def play_once(self):
                arm_tag = ArmTag("right" if self.dumbbell.get_pose().p[0] > 0 else "left")
                self.move(self.grasp_actor(self.dumbbell, arm_tag=arm_tag, pre_grasp_dis=0.1))
                self.move(self.move_by_displacement(arm_tag, z=0.1, move_axis="arm"))
                self.move(self.place_actor(self.dumbbell, target_pose=self.pad_pose, arm_tag=arm_tag, pre_dis=0.1, dis=0.0, constrain="align"))
        ''',
    "actor_list": {
        "self.dumbbell": {
            "name": "dumbbell",
            "description": "The dumbbell that needs to be moved to the colored pad.",
            "modelname": "052_dumbbell"
        },
        "self.pad": {
            "name": "pad",
            "description": "The colored pad that serves as the target placement location for the dumbbell.",
            "modelname": None
        },
        "self.pad_pose": {
            "name": "pad_pose",
            "description": "The target pose where the dumbbell should be placed on the pad.",
            "modelname": None
        }
    }
}


PICK_DUAL_BOTTLES_115_PERFUME = {
    "task_name": "pick_dual_bottles_115_perfume",
    "task_description": "Simultaneously grasp two perfume bottles using both arms, lift them up by 0.1 meters, and then place them at their respective target positions on the table.",
    "current_code": '''
class pick_dual_bottles_115_perfume(Base_Task):
    def load_actors(self):
        self.bottle1 = rand_create_actor(self, xlim=[-0.25, -0.05], ylim=[0.03, 0.23], modelname="115_perfume", rotate_rand=True, rotate_lim=[0, 1, 0], qpos=[0.66, 0.66, -0.25, -0.25], convex=True, model_id=0)
        self.bottle2 = rand_create_actor(self, xlim=[0.05, 0.25], ylim=[0.03, 0.23], modelname="115_perfume", rotate_rand=True, rotate_lim=[0, 1, 0], qpos=[0.65, 0.65, 0.27, 0.27], convex=True, model_id=0)
        self.left_target_pose = [-0.06, -0.105, 1, 0, 1, 0, 0]
        self.right_target_pose = [0.06, -0.105, 1, 0, 1, 0, 0]
    
    def play_once(self):
        bottle1_arm_tag = ArmTag("left")
        bottle2_arm_tag = ArmTag("right")
        self.move(self.grasp_actor(self.bottle1, arm_tag=bottle1_arm_tag, pre_grasp_dis=0.08), self.grasp_actor(self.bottle2, arm_tag=bottle2_arm_tag, pre_grasp_dis=0.08))
        self.move(self.move_by_displacement(arm_tag=bottle1_arm_tag, z=0.1), self.move_by_displacement(arm_tag=bottle2_arm_tag, z=0.1))
        self.move(self.place_actor(self.bottle1, target_pose=self.left_target_pose, arm_tag=bottle1_arm_tag, functional_point_id=0, pre_dis=0.0, dis=0.0, is_open=False), self.place_actor(self.bottle2, target_pose=self.right_target_pose, arm_tag=bottle2_arm_tag, functional_point_id=0, pre_dis=0.0, dis=0.0, is_open=False))
        ''',
    "actor_list": {
        "self.bottle1": {
            "name": "bottle1",
            "description": "The first perfume bottle to be picked up by the left arm.",
            "modelname": "115_perfume"
        },
        "self.bottle2": {
            "name": "bottle2",
            "description": "The second perfume bottle to be picked up by the right arm.",
            "modelname": "115_perfume"
        },
        "self.left_target_pose": {
            "name": "left_target_pose",
            "description": "The target pose where the first bottle should be placed by the left arm.",
            "modelname": None
        },
        "self.right_target_pose": {
            "name": "right_target_pose",
            "description": "The target pose where the second bottle should be placed by the right arm.",
            "modelname": None
        }
    }
}


PLACE_BREAD_BASKET_006_HAMBURG = {
    "task_name": "place_bread_basket_006_hamburg",
    "task_description": "Place hamburg bread pieces into a bread basket. The task involves picking up hamburg bread pieces from the table and placing them into the bread basket using single or dual arm manipulation depending on the positions of the bread pieces.",
    "current_code": '''
        class place_bread_basket_006_hamburg(Base_Task):
            def setup_demo(self, **kwargs):
                super()._init_task_env_(**kwargs)
            
            def load_actors(self):
                self.breadbasket = create_actor(scene=self, pose=rand_pos, modelname="076_breadbasket", convex=True, model_id=0)
                self.bread: list[Actor] = []
                self.bread_id = []
                for i in range(2):
                    hamburg = create_actor(scene=self, pose=rand_pos, modelname="006_hamburg", convex=True, model_id=0)
                    self.bread.append(hamburg)
            
            def play_once(self):
                # Logic for placing bread pieces into the basket using single or dual arm manipulation
                pass
            
            def check_success(self):
                # Check if all bread pieces are properly placed in the basket
                pass
        ''',
    "actor_list": {
        "self.breadbasket": {
            "name": "breadbasket",
            "description": "The bread basket that serves as the target container for placing the hamburg bread pieces.",
            "modelname": "076_breadbasket"
        },
        "self.bread": {
            "name": "bread",
            "description": "List of hamburg bread pieces that need to be placed into the bread basket.",
            "modelname": "006_hamburg"
        },
        "self.bread_id": {
            "name": "bread_id",
            "description": "List of IDs identifying different bread models used in the task.",
            "modelname": None
        },
        "self.basket_id": {
            "name": "basket_id",
            "description": "ID identifying the specific bread basket model variant.",
            "modelname": None
        }
    }
}


PLACE_BREAD_BASKET_035_APPLE = {
    "task_name": "place_bread_basket_035_apple",
    "task_description": "Place one or two apples (referred to as 'bread' in the code) into a bread basket. The task involves grasping the apples with appropriate arms based on their positions, moving them to the bread basket's functional point, and placing them inside. The system handles single apple, same-side apples, and opposite-side apples with different strategies.",
    "current_code": '''
        class place_bread_basket_035_apple(Base_Task):
            def setup_demo(self, **kwargs):
                super()._init_task_env_(**kwargs)

            def load_actors(self):
                self.breadbasket = create_actor(scene=self, pose=rand_pos, modelname="076_breadbasket", convex=True, model_id=0)
                self.bread: list[Actor] = []
                self.bread_id = []
                for i in range(2):
                    apple = create_actor(scene=self, pose=rand_pos, modelname="035_apple", convex=True, model_id=0)
                    self.bread.append(apple)

            def play_once(self):
                # Logic for grasping and placing apples into bread basket
                pass

            def check_success(self):
                # Check if all apples are placed inside the bread basket
                pass
        ''',
    "actor_list": {
        "self.breadbasket": {
            "name": "breadbasket",
            "description": "The bread basket that serves as the target container for placing the apples.",
            "modelname": "076_breadbasket"
        },
        "self.bread": {
            "name": "bread",
            "description": "List of apple actors that need to be placed into the bread basket. In this context, 'bread' refers to apples.",
            "modelname": "035_apple"
        },
        "self.bread_id": {
            "name": "bread_id",
            "description": "List of IDs for the bread/apple models, used for tracking different instances.",
            "modelname": None
        },
        "self.basket_id": {
            "name": "basket_id",
            "description": "ID for the bread basket model variant.",
            "modelname": None
        }
    }
}


PLACE_BREAD_BASKET_062_PLASTICBOX = {
    "task_name": "place_bread_basket_062_plasticbox",
    "task_description": "Place one or two bread items into a plastic box (bread basket) using single or dual arm manipulation depending on the bread positions.",
    "current_code": '''
        class place_bread_basket_062_plasticbox(Base_Task):
            def setup_demo(self, **kwargs):
                super()._init_task_env_(**kwargs)
            
            def load_actors(self):
                self.plasticbox = create_actor(scene=self, pose=rand_pos, modelname="062_plasticbox", convex=True, model_id=0)
                self.bread: list[Actor] = []
                self.bread_id = []
                for i in range(2):
                    bread_actor = create_actor(scene=self, pose=rand_pos, modelname="075_bread", convex=True, model_id=0)
                    self.bread.append(bread_actor)
            
            def play_once(self):
                def remove_bread(id, num):
                    arm_tag = ArmTag("right" if self.bread[id].get_pose().p[0] > 0 else "left")
                    self.move(self.grasp_actor(self.bread[id], arm_tag=arm_tag, pre_grasp_dis=0.07))
                    self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.1, move_axis="arm"))
                    breadbasket_pose = self.plasticbox.get_functional_point(0)
                    self.move(self.place_actor(self.bread[id], arm_tag=arm_tag, target_pose=breadbasket_pose, constrain="free", pre_dis=0.12))
                
                def remove():
                    id = 0 if self.bread[0].get_pose().p[0] < 0 else 1
                    self.move(self.grasp_actor(self.bread[id], arm_tag="left", pre_grasp_dis=0.05), self.grasp_actor(self.bread[id ^ 1], arm_tag="right", pre_grasp_dis=0.07))
                    self.move(self.move_by_displacement(arm_tag="left", z=0.05, move_axis="arm"), self.move_by_displacement(arm_tag="right", z=0.05, move_axis="arm"))
                    breadbasket_pose = self.plasticbox.get_functional_point(0)
                    self.move(self.place_actor(self.bread[id], arm_tag="left", target_pose=breadbasket_pose, constrain="free", pre_dis=0.13))
                    self.move(self.move_by_displacement(arm_tag="left", z=0.1, move_axis="arm"))
                    self.move(self.back_to_origin(arm_tag="left"), self.place_actor(self.bread[id ^ 1], arm_tag="right", target_pose=breadbasket_pose, constrain="free", pre_dis=0.13, dis=0.05))
                
                if (len(self.bread) <= 1 or (self.bread[0].get_pose().p[0] * self.bread[1].get_pose().p[0]) > 0):
                    if len(self.bread) == 1:
                        remove_bread(0, 0)
                    else:
                        id = (0 if self.bread[0].get_pose().p[1] < self.bread[1].get_pose().p[1] else 1)
                        remove_bread(id, 0)
                        remove_bread(id ^ 1, 1)
                else:
                    remove()
            
            def check_success(self):
                breadbasket_pose = self.plasticbox.get_pose().p
                check = True
                for i in range(len(self.bread)):
                    pose = self.bread[i].get_pose().p
                    if np.all(abs(pose[:2] - breadbasket_pose[:2]) < np.array([0.05, 0.05])) and (pose[2] > 0.73 + self.table_z_bias):
                        continue
                    else:
                        check = False
                return (check and self.robot.is_left_gripper_open() and self.robot.is_right_gripper_open())
        ''',
    "actor_list": {
        "self.plasticbox": {
            "name": "plasticbox",
            "description": "The plastic box that serves as a bread basket to place bread items into.",
            "modelname": "062_plasticbox"
        },
        "self.bread": {
            "name": "bread",
            "description": "List of bread actors that need to be placed into the plastic box.",
            "modelname": "075_bread"
        },
        "self.breadbasket_pose": {
            "name": "breadbasket_pose",
            "description": "The functional point of the plastic box where bread should be placed.",
            "modelname": None
        }
    }
}


PLACE_BREAD_SKILLET_006_HAMBURG = {
    "task_name": "place_bread_skillet_006_hamburg",
    "task_description": "Use dual arms to simultaneously grasp the skillet and hamburg bread, lift them, place the skillet at a predefined target pose, and then place the hamburg bread onto the functional point of the skillet.",
    "current_code": '''
        class place_bread_skillet_006_hamburg(Base_Task):
            def setup_demo(self, **kwags):
                super()._init_task_env_(**kwags, table_static=False)
            
            def load_actors(self):
                self.hamburg = create_actor(self, pose=rand_pos, modelname="006_hamburg", model_id=0, convex=True)
                self.skillet = create_actor(self, pose=rand_pos, modelname="106_skillet", model_id=0, convex=True)
            
            def play_once(self):
                arm_tag = ArmTag("right" if self.skillet.get_pose().p[0] > 0 else "left")
                self.move(self.grasp_actor(self.skillet, arm_tag=arm_tag), self.grasp_actor(self.hamburg, arm_tag=arm_tag.opposite))
                self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.1), self.move_by_displacement(arm_tag=arm_tag.opposite, z=0.1))
                target_pose = self.get_arm_pose(arm_tag=arm_tag)
                if arm_tag == "left":
                    target_pose[:2] = [-0.1, -0.05]
                    target_pose[2] -= 0.05
                    target_pose[3:] = [-0.707, 0, -0.707, 0]
                else:
                    target_pose[:2] = [0.1, -0.05]
                    target_pose[2] -= 0.05
                    target_pose[3:] = [0, 0.707, 0, -0.707]
                self.move(self.move_to_pose(arm_tag=arm_tag, target_pose=target_pose))
                target_pose = self.skillet.get_functional_point(0)
                self.move(self.place_actor(self.hamburg, target_pose=target_pose, arm_tag=arm_tag.opposite))
            
            def check_success(self):
                target_pose = self.skillet.get_functional_point(0)
                bread_pose = self.hamburg.get_pose().p
                return (np.all(abs(target_pose[:2] - bread_pose[:2]) < [0.035, 0.035]) and target_pose[2] > 0.76 + self.table_z_bias and bread_pose[2] > 0.76 + self.table_z_bias)
        ''',
    "actor_list": {
        "self.hamburg": {
            "name": "hamburg",
            "description": "The hamburg bread that needs to be placed onto the skillet.",
            "modelname": "006_hamburg"
        },
        "self.skillet": {
            "name": "skillet",
            "description": "The skillet that serves as the placement target for the hamburg bread.",
            "modelname": "106_skillet"
        },
        "self.target_pose": {
            "name": "target_pose",
            "description": "The target pose for placing the skillet and the functional point for placing the hamburg bread.",
            "modelname": None
        }
    }
}


PLACE_BREAD_SKILLET_035_APPLE = {
    "task_name": "place_bread_skillet_035_apple",
    "task_description": "Use dual arms to simultaneously grasp the skillet and apple, lift both objects, place the skillet at a predefined target pose, and then place the apple onto the functional point of the skillet.",
    "current_code": '''
        class place_bread_skillet_035_apple(Base_Task):
            def setup_demo(self, **kwags):
                super()._init_task_env_(**kwags, table_static=False)
            
            def load_actors(self):
                self.apple = create_actor(self, pose=rand_pos, modelname="035_apple", model_id=0, convex=True)
                self.skillet = create_actor(self, pose=rand_pos, modelname="106_skillet", model_id=0, convex=True)
            
            def play_once(self):
                arm_tag = ArmTag("right" if self.skillet.get_pose().p[0] > 0 else "left")
                self.move(self.grasp_actor(self.skillet, arm_tag=arm_tag), self.grasp_actor(self.apple, arm_tag=arm_tag.opposite))
                self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.1), self.move_by_displacement(arm_tag=arm_tag.opposite, z=0.1))
                target_pose = self.get_arm_pose(arm_tag=arm_tag)
                if arm_tag == "left":
                    target_pose[:2] = [-0.1, -0.05]
                    target_pose[2] -= 0.05
                    target_pose[3:] = [-0.707, 0, -0.707, 0]
                else:
                    target_pose[:2] = [0.1, -0.05]
                    target_pose[2] -= 0.05
                    target_pose[3:] = [0, 0.707, 0, -0.707]
                self.move(self.move_to_pose(arm_tag=arm_tag, target_pose=target_pose))
                target_pose = self.skillet.get_functional_point(0)
                self.move(self.place_actor(self.apple, target_pose=target_pose, arm_tag=arm_tag.opposite))
            
            def check_success(self):
                target_pose = self.skillet.get_functional_point(0)
                bread_pose = self.apple.get_pose().p
                return (np.all(abs(target_pose[:2] - bread_pose[:2]) < [0.035, 0.035]) and target_pose[2] > 0.76 + self.table_z_bias and bread_pose[2] > 0.76 + self.table_z_bias)
        ''',
    "actor_list": {
        "self.apple": {
            "name": "apple",
            "description": "The apple that needs to be placed onto the skillet.",
            "modelname": "035_apple"
        },
        "self.skillet": {
            "name": "skillet",
            "description": "The skillet that serves as the placement target for the apple.",
            "modelname": "106_skillet"
        },
        "self.target_pose": {
            "name": "target_pose",
            "description": "The target pose for placing the skillet and the functional point for placing the apple.",
            "modelname": None
        }
    }
}


PLACE_BREAD_SKILLET_052_DUMBBELL = {
    "task_name": "place_bread_skillet_052_dumbbell",
    "task_description": "First, grasp the skillet and bread (dumbbell) simultaneously with dual arms. Then lift both arms, place the skillet to a predefined target pose, and finally place the bread onto the functional point of the skillet.",
    "current_code": '''
        class place_bread_skillet_052_dumbbell(Base_Task):
            def setup_demo(self, **kwags):
                super()._init_task_env_(**kwags, table_static=False)
            
            def load_actors(self):
                self.dumbbell = create_actor(self, pose=rand_pos, modelname="052_dumbbell", model_id=0, convex=True)
                self.skillet = create_actor(self, pose=rand_pos, modelname="106_skillet", model_id=0, convex=True)
            
            def play_once(self):
                arm_tag = ArmTag("right" if self.skillet.get_pose().p[0] > 0 else "left")
                self.move(self.grasp_actor(self.skillet, arm_tag=arm_tag), self.grasp_actor(self.dumbbell, arm_tag=arm_tag.opposite))
                self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.1), self.move_by_displacement(arm_tag=arm_tag.opposite, z=0.1))
                target_pose = self.get_arm_pose(arm_tag=arm_tag)
                if arm_tag == "left":
                    target_pose[:2] = [-0.1, -0.05]
                    target_pose[2] -= 0.05
                    target_pose[3:] = [-0.707, 0, -0.707, 0]
                else:
                    target_pose[:2] = [0.1, -0.05]
                    target_pose[2] -= 0.05
                    target_pose[3:] = [0, 0.707, 0, -0.707]
                self.move(self.move_to_pose(arm_tag=arm_tag, target_pose=target_pose))
                target_pose = self.skillet.get_functional_point(0)
                self.move(self.place_actor(self.dumbbell, target_pose=target_pose, arm_tag=arm_tag.opposite))
            
            def check_success(self):
                target_pose = self.skillet.get_functional_point(0)
                bread_pose = self.dumbbell.get_pose().p
                return (np.all(abs(target_pose[:2] - bread_pose[:2]) < [0.035, 0.035]) and target_pose[2] > 0.76 + self.table_z_bias and bread_pose[2] > 0.76 + self.table_z_bias)
        ''',
    "actor_list": {
        "self.dumbbell": {
            "name": "dumbbell",
            "description": "The dumbbell representing bread that needs to be placed onto the skillet.",
            "modelname": "052_dumbbell"
        },
        "self.skillet": {
            "name": "skillet",
            "description": "The skillet that serves as the placement target for the bread.",
            "modelname": "106_skillet"
        },
        "self.target_pose": {
            "name": "target_pose",
            "description": "The target pose for placing the skillet and the functional point for placing the bread.",
            "modelname": None
        }
    }
}


PLACE_BREAD_SKILLET_073_RUBIKSCUBE = {
    "task_name": "place_bread_skillet_073_rubikscube",
    "task_description": "First, grasp the skillet and rubikscube simultaneously with dual arms. Then lift both arms, move the skillet to a predefined target pose, and finally place the rubikscube onto the skillet's functional point.",
    "current_code": '''
        class place_bread_skillet_073_rubikscube(Base_Task):
            def setup_demo(self, **kwags):
                super()._init_task_env_(**kwags, table_static=False)
            
            def load_actors(self):
                self.rubikscube = create_actor(self, pose=rand_pos, modelname="073_rubikscube", model_id=0, convex=True)
                self.skillet = create_actor(self, pose=rand_pos, modelname="106_skillet", model_id=0, convex=True)
            
            def play_once(self):
                arm_tag = ArmTag("right" if self.skillet.get_pose().p[0] > 0 else "left")
                self.move(self.grasp_actor(self.skillet, arm_tag=arm_tag, pre_grasp_dis=0.07, gripper_pos=0), self.grasp_actor(self.rubikscube, arm_tag=arm_tag.opposite, pre_grasp_dis=0.07, gripper_pos=0))
                self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.1, move_axis="arm"), self.move_by_displacement(arm_tag=arm_tag.opposite, z=0.1))
                target_pose = self.get_arm_pose(arm_tag=arm_tag)
                if arm_tag == "left":
                    target_pose[:2] = [-0.1, -0.05]
                    target_pose[2] -= 0.05
                    target_pose[3:] = [-0.707, 0, -0.707, 0]
                else:
                    target_pose[:2] = [0.1, -0.05]
                    target_pose[2] -= 0.05
                    target_pose[3:] = [0, 0.707, 0, -0.707]
                self.move(self.move_to_pose(arm_tag=arm_tag, target_pose=target_pose))
                target_pose = self.skillet.get_functional_point(0)
                self.move(self.place_actor(self.rubikscube, target_pose=target_pose, arm_tag=arm_tag.opposite, constrain="free", pre_dis=0.05, dis=0.05))
            
            def check_success(self):
                target_pose = self.skillet.get_functional_point(0)
                bread_pose = self.rubikscube.get_pose().p
                return (np.all(abs(target_pose[:2] - bread_pose[:2]) < [0.035, 0.035]) and target_pose[2] > 0.76 + self.table_z_bias and bread_pose[2] > 0.76 + self.table_z_bias)
    ''',
    "actor_list": {
        "self.rubikscube": {
            "name": "rubikscube",
            "description": "The rubikscube that needs to be placed onto the skillet.",
            "modelname": "073_rubikscube"
        },
        "self.skillet": {
            "name": "skillet",
            "description": "The skillet that is first grasped and moved, then used as a placement target for the rubikscube.",
            "modelname": "106_skillet"
        },
        "self.target_pose": {
            "name": "target_pose",
            "description": "The target pose for placing the skillet and the functional point for placing the rubikscube.",
            "modelname": None
        }
    }
}


PLACE_CANS_PLASTICBOX_001_BOTTLE = {
    "task_name": "place_cans_plasticbox_001_bottle",
    "task_description": "Use dual arms to grasp two bottles, lift them up, and place them into a plastic box at specified functional points. First place the left bottle at functional point 1, then place the right bottle at functional point 0, with both arms returning to origin positions after completion.",
    "current_code": '''
        class place_cans_plasticbox_001_bottle(Base_Task):
            def load_actors(self):
                self.plasticbox = create_actor(scene=self, pose=rand_pos_1, modelname="062_plasticbox", convex=True, model_id=0)
                self.bottle = create_actor(scene=self, pose=rand_pos_2, modelname="001_bottle", convex=True, model_id=0)
                self.object2 = create_actor(scene=self, pose=rand_pos_3, modelname="001_bottle", convex=True, model_id=0)
            
            def play_once(self):
                # Grasp both objects with dual arms
                # Lift up both arms after grasping
                # Place left object into plastic box at target point 1
                # Left arm moves back to origin while right arm places object into plastic box at target point 0
                # Right arm moves back to original position
        ''',
    "actor_list": {
        "self.plasticbox": {
            "name": "plasticbox",
            "description": "The plastic box that serves as the target container for placing the bottles.",
            "modelname": "062_plasticbox"
        },
        "self.bottle": {
            "name": "bottle",
            "description": "The first bottle to be grasped by the left arm and placed into the plastic box.",
            "modelname": "001_bottle"
        },
        "self.object2": {
            "name": "object2",
            "description": "The second bottle to be grasped by the right arm and placed into the plastic box.",
            "modelname": "001_bottle"
        }
    }
}


PLACE_CANS_PLASTICBOX_115_PERFUME = {
    "task_name": "place_cans_plasticbox_115_perfume",
    "task_description": "Use dual arms to grasp two perfume cans and place them into a plastic box at specified functional points. First grasp both objects, lift them up, then place the left object into the box, followed by placing the right object into the box while the left arm returns to origin.",
    "current_code": '''
        class place_cans_plasticbox_115_perfume(Base_Task):
            def load_actors(self):
                self.plasticbox = create_actor(scene=self, pose=rand_pos_1, modelname="062_plasticbox", convex=True, model_id=0)
                self.perfume = create_actor(scene=self, pose=rand_pos_2, modelname="115_perfume", convex=True, model_id=0)
                self.object2 = create_actor(scene=self, pose=rand_pos_3, modelname="115_perfume", convex=True, model_id=0)
            
            def play_once(self):
                # Grasp both objects with dual arms
                self.move(self.grasp_actor(self.perfume, arm_tag=arm_tag_left, pre_grasp_dis=0.1), self.grasp_actor(self.object2, arm_tag=arm_tag_right, pre_grasp_dis=0.1))
                # Lift up both arms after grasping
                self.move(self.move_by_displacement(arm_tag=arm_tag_left, z=0.2), self.move_by_displacement(arm_tag=arm_tag_right, z=0.2))
                # Place left object into plastic box at target point 1
                self.move(self.place_actor(self.perfume, arm_tag=arm_tag_left, target_pose=self.plasticbox.get_functional_point(1), constrain="free", pre_dis=0.1))
                # Place right object into plastic box at target point 0
                self.move(self.back_to_origin(arm_tag=arm_tag_left), self.place_actor(self.object2, arm_tag=arm_tag_right, target_pose=self.plasticbox.get_functional_point(0), constrain="free", pre_dis=0.1))
                # Both arms return to original positions
                self.move(self.back_to_origin(arm_tag=arm_tag_right))
        ''',
    "actor_list": {
        "self.plasticbox": {
            "name": "plasticbox",
            "description": "The plastic box that serves as the target container for placing the perfume cans.",
            "modelname": "062_plasticbox"
        },
        "self.perfume": {
            "name": "perfume",
            "description": "The first perfume can to be grasped and placed into the plastic box.",
            "modelname": "115_perfume"
        },
        "self.object2": {
            "name": "object2",
            "description": "The second perfume can to be grasped and placed into the plastic box.",
            "modelname": "115_perfume"
        }
    }
}


PLACE_EMPTY_CUP_008_TRAY = {
    "task_name": "place_empty_cup_008_tray",
    "task_description": "Pick up an empty cup and place it onto a tray. First, determine which arm to use based on the cup's position, then grasp the cup, lift it up, and place it onto the tray's functional point. Finally, lift the arm slightly to avoid collision.",
    "current_code": '''
        class place_empty_cup_008_tray(Base_Task):
            def setup_demo(self, **kwags):
                super()._init_task_env_(**kwags)

            def load_actors(self):
                self.cup = rand_create_actor(
                    self,
                    xlim=cup_xlim[tag],
                    ylim=[-0.2, 0.05],
                    modelname="021_cup",
                    rotate_rand=False,
                    qpos=[0.5, 0.5, 0.5, 0.5],
                    convex=True,
                    model_id=0,
                )
                self.tray = create_actor(
                    self.scene,
                    pose=coaster_pose,
                    modelname="008_tray",
                    convex=True,
                    model_id=0,
                )

            def play_once(self):
                arm_tag = ArmTag("right" if cup_pose[0] > 0 else "left")
                self.move(self.close_gripper(arm_tag, pos=0.6))
                self.move(
                    self.grasp_actor(
                        self.cup,
                        arm_tag,
                        pre_grasp_dis=0.1,
                        contact_point_id=[0, 2][int(arm_tag == "left")],
                    ))
                self.move(self.move_by_displacement(arm_tag, z=0.08, move_axis="arm"))
                target_pose = self.tray.get_functional_point(0)
                self.move(self.place_actor(
                    self.cup,
                    arm_tag,
                    target_pose=target_pose,
                    functional_point_id=0,
                    pre_dis=0.05,
                ))
                self.move(self.move_by_displacement(arm_tag, z=0.05, move_axis="arm"))
                return self.info

            def check_success(self):
                cup_pose = self.cup.get_functional_point(0, "pose").p
                coaster_pose = self.tray.get_functional_point(0, "pose").p
                return (
                    np.sum(pow(cup_pose[:2] - coaster_pose[:2], 2)) < eps**2 and abs(cup_pose[2] - coaster_pose[2]) < 0.015
                    and self.is_left_gripper_open() and self.is_right_gripper_open())
    ''',
    "actor_list": {
        "self.cup": {
            "name": "cup",
            "description": "The empty cup that needs to be picked up and placed onto the tray.",
            "modelname": "021_cup"
        },
        "self.tray": {
            "name": "tray",
            "description": "The tray where the cup should be placed.",
            "modelname": "008_tray"
        },
        "target_pose": {
            "name": "target_pose",
            "description": "The functional point on the tray where the cup should be placed.",
            "modelname": None
        }
    }
}


PLACE_FAN_024_SCANNER = {
    "task_name": "place_fan_024_scanner",
    "task_description": "Pick up the scanner with the appropriate arm based on its position, lift it slightly, and then place it onto a colored pad with alignment constraints.",
    "current_code": '''
        class place_fan_024_scanner(Base_Task):
            def setup_demo(self, is_test=False, **kwargs):
                super()._init_task_env_(**kwargs)

            def load_actors(self):
                self.scanner = create_actor(
                    scene=self,
                    pose=rand_pos,
                    modelname="024_scanner",
                    convex=True,
                    model_id=0,
                )
                self.pad = create_box(
                    scene=self.scene,
                    pose=rand_pos,
                    half_size=(0.05, 0.05, 0.001),
                    color=self.color_value,
                    name="box",
                )
                self.target_pose = target_pose.tolist() + [1, 0, 0, 0]

            def play_once(self):
                arm_tag = ArmTag("right" if self.scanner.get_pose().p[0] > 0 else "left")
                self.move(self.grasp_actor(self.scanner, arm_tag=arm_tag, pre_grasp_dis=0.05))
                self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.05))
                self.move(
                    self.place_actor(
                        self.scanner,
                        arm_tag=arm_tag,
                        target_pose=self.target_pose,
                        constrain="align",
                        pre_dis=0.04,
                        dis=0.005,
                    ))
    ''',
    "actor_list": {
        "self.scanner": {
            "name": "scanner",
            "description": "The scanner object that needs to be picked up and placed onto the pad.",
            "modelname": "024_scanner"
        },
        "self.pad": {
            "name": "pad",
            "description": "The colored pad where the scanner should be placed.",
            "modelname": None
        },
        "self.target_pose": {
            "name": "target_pose",
            "description": "The target pose for placing the scanner onto the pad.",
            "modelname": None
        },
        "self.color_name": {
            "name": "color_name",
            "description": "The name of the color assigned to the pad.",
            "modelname": None
        }
    }
}


PLACE_FAN_077_PHONE = {
    "task_name": "place_fan_077_phone",
    "task_description": "Pick up the phone and place it onto a colored pad with specific orientation constraints. The task involves selecting the appropriate arm based on the phone's position, grasping the phone, lifting it, and then precisely placing it on the target pad.",
    "current_code": '''
        class place_fan_077_phone(Base_Task):
            def setup_demo(self, is_test=False, **kwargs):
                super()._init_task_env_(**kwargs)
            
            def load_actors(self):
                self.phone = create_actor(scene=self, pose=rand_pos, modelname="077_phone", convex=True, model_id=0)
                self.pad = create_box(scene=self.scene, pose=rand_pos, half_size=(0.05, 0.05, 0.001), color=self.color_value, name="box")
                self.target_pose = target_pose.tolist() + [1, 0, 0, 0]
            
            def play_once(self):
                arm_tag = ArmTag("right" if self.phone.get_pose().p[0] > 0 else "left")
                self.move(self.grasp_actor(self.phone, arm_tag=arm_tag, pre_grasp_dis=0.05))
                self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.05))
                self.move(self.place_actor(self.phone, arm_tag=arm_tag, target_pose=self.target_pose, constrain="align", pre_dis=0.04, dis=0.005))
            
            def check_success(self):
                return (np.all(abs(fan_qpose - target_qpose) < eps[-4:]) and self.robot.is_left_gripper_open() and self.robot.is_right_gripper_open())
    ''',
    "actor_list": {
        "self.phone": {
            "name": "phone",
            "description": "The phone object that needs to be picked up and placed onto the pad.",
            "modelname": "077_phone"
        },
        "self.pad": {
            "name": "pad",
            "description": "The colored pad where the phone should be placed.",
            "modelname": "box"
        },
        "self.target_pose": {
            "name": "target_pose",
            "description": "The target pose where the phone should be placed on the pad.",
            "modelname": None
        },
        "self.color_name": {
            "name": "color_name",
            "description": "The name of the color assigned to the pad.",
            "modelname": None
        },
        "self.fan_id": {
            "name": "fan_id",
            "description": "Randomly selected fan identifier from available options.",
            "modelname": None
        }
    }
}


PLACE_FAN_092_NOTEBOOK = {
    "task_name": "place_fan_092_notebook",
    "task_description": "First, grasp the notebook with the arm closer to it based on its x-coordinate position. Then lift the notebook slightly and place it onto the colored pad with alignment constraint. The task involves moving the notebook to a target pose on the pad.",
    "current_code": '''
        class place_fan_092_notebook(Base_Task):
            def setup_demo(self, is_test=False, **kwargs):
                super()._init_task_env_(**kwargs)
            
            def load_actors(self):
                self.notebook = create_actor(
                    scene=self,
                    pose=rand_pos,
                    modelname="092_notebook",
                    convex=True,
                    model_id=0,
                )
                self.pad = create_box(
                    scene=self.scene,
                    pose=rand_pos,
                    half_size=(0.05, 0.05, 0.001),
                    color=self.color_value,
                    name="box",
                )
                self.target_pose = target_pose.tolist() + [1, 0, 0, 0]
            
            def play_once(self):
                arm_tag = ArmTag("right" if self.notebook.get_pose().p[0] > 0 else "left")
                self.move(self.grasp_actor(self.notebook, arm_tag=arm_tag, pre_grasp_dis=0.05))
                self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.05))
                self.move(self.place_actor(self.notebook, arm_tag=arm_tag, target_pose=self.target_pose, constrain="align", pre_dis=0.04, dis=0.005))
    ''',
    "actor_list": {
        "self.notebook": {
            "name": "notebook",
            "description": "The notebook that needs to be grasped and placed onto the pad.",
            "modelname": "092_notebook"
        },
        "self.pad": {
            "name": "pad",
            "description": "The colored pad where the notebook should be placed.",
            "modelname": "box"
        },
        "self.target_pose": {
            "name": "target_pose",
            "description": "The target pose on the pad where the notebook should be placed.",
            "modelname": None
        },
        "self.color_name": {
            "name": "color_name",
            "description": "The name of the color assigned to the pad.",
            "modelname": None
        }
    }
}


PLACE_MOUSE_PAD_048_STAPLER = {
    "task_name": "place_mouse_pad_048_stapler",
    "task_description": "Pick up the stapler with the appropriate arm based on its position, lift it up, and place it on the colored target pad with alignment constraint.",
    "current_code": '''
        class place_mouse_pad_048_stapler(Base_Task):
            def setup_demo(self, **kwags):
                super()._init_task_env_(**kwags)

            def load_actors(self):
                self.stapler = create_actor(
                    scene=self,
                    pose=rand_pos,
                    modelname="048_stapler",
                    convex=True,
                    model_id=0,
                )
                self.target = create_box(
                    scene=self,
                    pose=target_rand_pose,
                    half_size=half_size,
                    color=self.color_value,
                    name="box",
                    is_static=True,
                )
                self.target_pose = self.target.get_pose().p.tolist() + [0, 0, 0, 1]

            def play_once(self):
                arm_tag = ArmTag("right" if self.stapler.get_pose().p[0] > 0 else "left")
                self.move(self.grasp_actor(self.stapler, arm_tag=arm_tag, pre_grasp_dis=0.1))
                self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.1))
                self.move(self.place_actor(self.stapler, arm_tag=arm_tag, target_pose=self.target_pose, constrain="align", pre_dis=0.07, dis=0.005))
                return self.info

            def check_success(self):
                mouse_pose = self.stapler.get_pose().p
                target_pos = self.target.get_pose().p
                return (np.all(abs(mouse_pose[:2] - target_pos[:2]) < np.array([0.015, 0.012])) and self.robot.is_left_gripper_open() and self.robot.is_right_gripper_open())
        ''',
    "actor_list": {
        "self.stapler": {
            "name": "stapler",
            "description": "The stapler that needs to be picked up and placed on the target pad.",
            "modelname": "048_stapler"
        },
        "self.target": {
            "name": "target",
            "description": "The colored target pad where the stapler should be placed.",
            "modelname": None
        },
        "self.target_pose": {
            "name": "target_pose",
            "description": "The target pose for placing the stapler on the pad with alignment constraint.",
            "modelname": None
        }
    }
}


PLACE_MOUSE_PAD_077_PHONE = {
    "task_name": "place_mouse_pad_077_phone",
    "task_description": "Pick up the phone and place it on the colored target pad. The task involves grasping the phone with the appropriate arm based on its position, lifting it, and then precisely placing it on the target pad with alignment constraints.",
    "current_code": '''
        class place_mouse_pad_077_phone(Base_Task):
            def setup_demo(self, **kwags):
                super()._init_task_env_(**kwags)
            
            def load_actors(self):
                self.phone = create_actor(scene=self, pose=rand_pos, modelname="077_phone", convex=True, model_id=0)
                self.phone.set_mass(0.05)
                self.target = create_box(scene=self, pose=target_rand_pose, half_size=[0.035, 0.065, 0.0005], color=self.color_value, name="box", is_static=True)
                self.target_pose = self.target.get_pose().p.tolist() + [0, 0, 0, 1]
            
            def play_once(self):
                arm_tag = ArmTag("right" if self.phone.get_pose().p[0] > 0 else "left")
                self.move(self.grasp_actor(self.phone, arm_tag=arm_tag, pre_grasp_dis=0.1))
                self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.1))
                self.move(self.place_actor(self.phone, arm_tag=arm_tag, target_pose=self.target_pose, constrain="align", pre_dis=0.07, dis=0.005))
            
            def check_success(self):
                mouse_pose = self.phone.get_pose().p
                target_pos = self.target.get_pose().p
                return (np.all(abs(mouse_pose[:2] - target_pos[:2]) < np.array([0.015, 0.012])) and self.robot.is_left_gripper_open() and self.robot.is_right_gripper_open())
        ''',
    "actor_list": {
        "self.phone": {
            "name": "phone",
            "description": "The phone that needs to be picked up and placed on the target pad.",
            "modelname": "077_phone"
        },
        "self.target": {
            "name": "target",
            "description": "The colored target pad where the phone should be placed.",
            "modelname": "box"
        },
        "self.target_pose": {
            "name": "target_pose",
            "description": "The target pose for placing the phone on the pad.",
            "modelname": None
        }
    }
}


PLACE_MOUSE_PAD_079_REMOTECONTROL = {
    "task_name": "place_mouse_pad_079_remotecontrol",
    "task_description": "Pick up the remote control and place it on the colored target pad with proper alignment. The task involves grasping the remote control, lifting it, and precisely placing it on the target location while maintaining orientation constraints.",
    "current_code": '''
        class place_mouse_pad_079_remotecontrol(Base_Task):
            def setup_demo(self, **kwags):
                super()._init_task_env_(**kwags)

            def load_actors(self):
                self.remotecontrol = create_actor(
                    scene=self,
                    pose=rand_pos,
                    modelname="079_remotecontrol",
                    convex=True,
                    model_id=0,
                )
                self.target = create_box(
                    scene=self,
                    pose=target_rand_pose,
                    half_size=half_size,
                    color=self.color_value,
                    name="box",
                    is_static=True,
                )
                self.target_pose = self.target.get_pose().p.tolist() + [0, 0, 0, 1]

            def play_once(self):
                arm_tag = ArmTag("right" if self.remotecontrol.get_pose().p[0] > 0 else "left")
                self.move(self.grasp_actor(self.remotecontrol, arm_tag=arm_tag, pre_grasp_dis=0.1))
                self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.1))
                self.move(self.place_actor(self.remotecontrol, arm_tag=arm_tag, target_pose=self.target_pose, constrain="align", pre_dis=0.07, dis=0.005))

            def check_success(self):
                mouse_pose = self.remotecontrol.get_pose().p
                target_pos = self.target.get_pose().p
                return (np.all(abs(mouse_pose[:2] - target_pos[:2]) < np.array([0.015, 0.012])) and self.robot.is_left_gripper_open() and self.robot.is_right_gripper_open())
        ''',
    "actor_list": {
        "self.remotecontrol": {
            "name": "remotecontrol",
            "description": "The remote control object that needs to be picked up and placed on the target pad.",
            "modelname": "079_remotecontrol"
        },
        "self.target": {
            "name": "target",
            "description": "The colored target pad where the remote control should be placed.",
            "modelname": None
        },
        "self.target_pose": {
            "name": "target_pose",
            "description": "The target pose for placing the remote control, derived from the target pad position with identity orientation.",
            "modelname": None
        }
    }
}


PUT_BOTTLES_DUSTBIN_001_BOTTLE = {
    "task_name": "put_bottles_dustbin_001_bottle",
    "task_description": "Pick up multiple bottles and place them inside the dustbin. The task involves sorting bottles by their positions, using different arms based on bottle location, and coordinating arm movements to successfully place all bottles in the dustbin.",
    "current_code": '''
        class put_bottles_dustbin_001_bottle(Base_Task):
            def setup_demo(self, **kwags):
                super()._init_task_env_(table_xy_bias=[0.3, 0], **kwags)

            def load_actors(self):
                self.bottles = []
                self.bottles_data = []
                self.bottle_id = [1, 2, 3]
                self.bottle_num = 3
                for i in range(self.bottle_num):
                    bottle = create_bottle(self.bottle_id[i])
                    self.bottles.append(bottle)
                    self.add_prohibit_area(bottle, padding=0.1)

                self.dustbin = create_actor(
                    self.scene,
                    pose=sapien.Pose([-0.45, 0, 0], [0.5, 0.5, 0.5, 0.5]),
                    modelname="011_dustbin",
                    convex=True,
                    is_static=True,
                )
                self.right_middle_pose = [0, 0.0, 0.88, 0, 1, 0, 0]

            def play_once(self):
                bottle_lst = sorted(self.bottles, key=lambda x: [x.get_pose().p[0] > 0, x.get_pose().p[1]])
                for i in range(self.bottle_num):
                    bottle = bottle_lst[i]
                    arm_tag = ArmTag("left" if bottle.get_pose().p[0] < 0 else "right")
                    # Perform grasping and placement operations
                return self.info
        ''',
    "actor_list": {
        "self.bottles": {
            "name": "bottles",
            "description": "Multiple bottles that need to be picked up and placed in the dustbin.",
            "modelname": "001_bottle"
        },
        "self.dustbin": {
            "name": "dustbin",
            "description": "The dustbin where bottles should be placed.",
            "modelname": "011_dustbin"
        },
        "self.right_middle_pose": {
            "name": "right_middle_pose",
            "description": "Intermediate position used for bottle placement coordination.",
            "modelname": None
        }
    }
}


ROTATE_QRCODE_052_DUMBBELL = {
    "task_name": "rotate_qrcode_052_dumbbell",
    "task_description": "Pick up a dumbbell with QR code, lift it vertically, and place it at a target position with specific orientation constraints. The arm used depends on the initial position of the dumbbell (left arm if on left side, right arm otherwise).",
    "current_code": '''
        class rotate_qrcode_052_dumbbell(Base_Task):
            def setup_demo(self, **kwags):
                super()._init_task_env_(**kwags)

            def load_actors(self):
                self.dumbbell = create_actor(
                    self,
                    pose=qrcode_pose,
                    modelname="052_dumbbell",
                    convex=True,
                    model_id=0,
                )
                self.target_pose = [target_x, -0.15, 0.74 + self.table_z_bias, 1, 0, 0, 0]

            def play_once(self):
                arm_tag = ArmTag("left" if self.dumbbell.get_pose().p[0] < 0 else "right")
                self.move(self.grasp_actor(self.dumbbell, arm_tag=arm_tag, pre_grasp_dis=0.05))
                self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.07))
                self.move(self.place_actor(self.dumbbell, arm_tag=arm_tag, target_pose=self.target_pose, pre_dis=0.07, dis=0.01, constrain="align"))

            def check_success(self):
                qrcode_quat = self.dumbbell.get_pose().q
                qrcode_pos = self.dumbbell.get_pose().p
                target_quat = [0.707, 0.707, 0, 0]
                return (np.all(np.abs(qrcode_quat - target_quat) < eps) and qrcode_pos[2] < 0.75 + self.table_z_bias and self.is_left_gripper_open() and self.is_right_gripper_open())
        ''',
    "actor_list": {
        "self.dumbbell": {
            "name": "dumbbell",
            "description": "The dumbbell with QR code that needs to be picked up, lifted, and placed at target position.",
            "modelname": "052_dumbbell"
        },
        "self.target_pose": {
            "name": "target_pose",
            "description": "The target position and orientation where the dumbbell should be placed.",
            "modelname": None
        }
    }
}


ROTATE_QRCODE_062_PLASTICBOX = {
    "task_name": "rotate_qrcode_062_plasticbox",
    "task_description": "Pick up a plastic box with a QR code, lift it vertically, and place it at a target position with proper orientation. The task involves determining which arm to use based on the box's initial position, grasping the box, lifting it, and then placing it with alignment constraints.",
    "current_code": '''
        class rotate_qrcode_062_plasticbox(Base_Task):
            def setup_demo(self, **kwags):
                super()._init_task_env_(**kwags)

            def load_actors(self):
                qrcode_pose = rand_pose(
                    xlim=[-0.25, 0.25],
                    ylim=[-0.2, 0.0],
                    qpos=[0, 0, 0.707, 0.707],
                    rotate_rand=True,
                    rotate_lim=[0, 0.7, 0],
                )
                while abs(qrcode_pose.p[0]) < 0.05:
                    qrcode_pose = rand_pose(
                        xlim=[-0.25, 0.25],
                        ylim=[-0.2, 0.0],
                        qpos=[0, 0, 0.707, 0.707],
                        rotate_rand=True,
                        rotate_lim=[0, 0.7, 0],
                    )

                self.model_id = np.random.choice([0, 1, 2, 3], 1)[0]
                self.qrcode = create_actor(
                    self,
                    pose=qrcode_pose,
                    modelname="062_plasticbox",
                    convex=True,
                    model_id=0,
                )

                self.add_prohibit_area(self.qrcode, padding=0.12)
                target_x = -0.2 if self.qrcode.get_pose().p[0] < 0 else 0.2
                self.target_pose = [target_x, -0.15, 0.74 + self.table_z_bias, 1, 0, 0, 0]

            def play_once(self):
                arm_tag = ArmTag("left" if self.qrcode.get_pose().p[0] < 0 else "right")
                self.move(self.grasp_actor(self.qrcode, arm_tag=arm_tag, pre_grasp_dis=0.05))
                self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.07))
                self.move(
                    self.place_actor(
                        self.qrcode,
                        arm_tag=arm_tag,
                        target_pose=self.target_pose,
                        pre_dis=0.07,
                        dis=0.01,
                        constrain="align",
                    ))
                self.info["info"] = {
                    "{A}": f"plasticbox/base{self.model_id}",
                    "{a}": str(arm_tag),
                }
                return self.info

            def check_success(self):
                qrcode_quat = self.qrcode.get_pose().q
                qrcode_pos = self.qrcode.get_pose().p
                target_quat = [0.707, 0.707, 0, 0]
                if qrcode_quat[0] < 0:
                    qrcode_quat = qrcode_quat * -1
                eps = 0.05
                return (np.all(np.abs(qrcode_quat - target_quat) < eps) and qrcode_pos[2] < 0.75 + self.table_z_bias
                        and self.is_left_gripper_open() and self.is_right_gripper_open())
    ''',
    "actor_list": {
        "self.qrcode": {
            "name": "qrcode",
            "description": "The plastic box with QR code that needs to be picked up, lifted, and placed at target position.",
            "modelname": "062_plasticbox"
        },
        "self.target_pose": {
            "name": "target_pose",
            "description": "The target position and orientation where the plastic box should be placed.",
            "modelname": None
        }
    }
}


ROTATE_QRCODE_073_RUBIKSCUBE = {
    "task_name": "rotate_qrcode_073_rubikscube",
    "task_description": "Pick up the Rubik's cube with the appropriate arm based on its position, lift it vertically, and place it at the target position with proper orientation alignment.",
    "current_code": '''
class rotate_qrcode_073_rubikscube(Base_Task):
    def setup_demo(self, **kwags):
        super()._init_task_env_(**kwags)

    def load_actors(self):
        qrcode_pose = rand_pose(
            xlim=[-0.25, 0.25],
            ylim=[-0.2, 0.0],
            qpos=[0, 0, 0.707, 0.707],
            rotate_rand=True,
            rotate_lim=[0, 0.7, 0],
        )
        while abs(qrcode_pose.p[0]) < 0.05:
            qrcode_pose = rand_pose(
                xlim=[-0.25, 0.25],
                ylim=[-0.2, 0.0],
                qpos=[0, 0, 0.707, 0.707],
                rotate_rand=True,
                rotate_lim=[0, 0.7, 0],
            )

        self.model_id = np.random.choice([0, 1, 2, 3], 1)[0]
        self.rubikscube = create_actor(
            self,
            pose=qrcode_pose,
            modelname="073_rubikscube",
            convex=True,
            model_id=0,
        )

        self.add_prohibit_area(self.rubikscube, padding=0.12)
        target_x = -0.2 if self.rubikscube.get_pose().p[0] < 0 else 0.2
        self.target_pose = [target_x, -0.15, 0.74 + self.table_z_bias, 1, 0, 0, 0]

    def play_once(self):
        arm_tag = ArmTag("left" if self.rubikscube.get_pose().p[0] < 0 else "right")
        self.move(self.grasp_actor(self.rubikscube, arm_tag=arm_tag, pre_grasp_dis=0.05))
        self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.07))
        self.move(
            self.place_actor(
                self.rubikscube,
                arm_tag=arm_tag,
                target_pose=self.target_pose,
                pre_dis=0.07,
                dis=0.01,
                constrain="align",
            ))

        self.info["info"] = {
            "{A}": f"070_paymentsign/base{self.model_id}",
            "{a}": str(arm_tag),
        }
        return self.info

    def check_success(self):
        qrcode_quat = self.rubikscube.get_pose().q
        qrcode_pos = self.rubikscube.get_pose().p
        target_quat = [0.707, 0.707, 0, 0]
        if qrcode_quat[0] < 0:
            qrcode_quat = qrcode_quat * -1
        eps = 0.05
        return (np.all(np.abs(qrcode_quat - target_quat) < eps) and qrcode_pos[2] < 0.75 + self.table_z_bias
                and self.is_left_gripper_open() and self.is_right_gripper_open())
    ''',
    "actor_list": {
        "self.rubikscube": {
            "name": "rubikscube",
            "description": "The Rubik's cube that needs to be picked up, lifted, and placed at the target position with proper orientation.",
            "modelname": "073_rubikscube"
        },
        "self.target_pose": {
            "name": "target_pose",
            "description": "The target position and orientation where the Rubik's cube should be placed.",
            "modelname": None
        },
        "self.model_id": {
            "name": "model_id",
            "description": "Randomly selected model identifier for the task.",
            "modelname": None
        }
    }
}


SCAN_OBJECT_062_PLASTICBOX = {
    "task_name": "scan_object_062_plasticbox",
    "task_description": "Use two robotic arms to grasp a scanner and a plastic box, move them to designated positions, align the scanner with the plastic box for scanning, and verify the alignment success.",
    "current_code": '''
        class scan_object_062_plasticbox(Base_Task):
            def setup_demo(self, **kwags):
                super()._init_task_env_(**kwags)

            def load_actors(self):
                self.scanner = create_actor(scene=self.scene, pose=scanner_pose, modelname="024_scanner", convex=True, model_id=0)
                self.plasticbox = create_actor(scene=self.scene, pose=object_pose, modelname="062_plasticbox", convex=True, model_id=0)

            def play_once(self):
                scanner_arm_tag = ArmTag("left" if self.scanner.get_pose().p[0] < 0 else "right")
                object_arm_tag = scanner_arm_tag.opposite
                self.move(self.grasp_actor(self.scanner, arm_tag=scanner_arm_tag, pre_grasp_dis=0.08), self.grasp_actor(self.plasticbox, arm_tag=object_arm_tag, pre_grasp_dis=0.08))
                self.move(self.move_by_displacement(arm_tag=scanner_arm_tag, x=0.05 if scanner_arm_tag == "right" else -0.05, z=0.13), self.move_by_displacement(arm_tag=object_arm_tag, x=0.05 if object_arm_tag == "right" else -0.05, z=0.13))
                object_target_pose = self.right_object_target_pose if object_arm_tag == "right" else self.left_object_target_pose
                self.move(self.place_actor(self.plasticbox, arm_tag=object_arm_tag, target_pose=object_target_pose, pre_dis=0.0, dis=0.0, is_open=False))
                self.move(self.place_actor(self.scanner, arm_tag=scanner_arm_tag, target_pose=self.plasticbox.get_functional_point(1), functional_point_id=0, pre_dis=0.05, dis=0.05, is_open=False))

            def check_success(self):
                return (np.all(np.abs(object_pose1 - scanner_func_pose[:3]) < eps) and dis > 0 and dis < 0.07 and self.is_left_gripper_close() and self.is_right_gripper_close())
        ''',
    "actor_list": {
        "self.scanner": {
            "name": "scanner",
            "description": "The scanner used to scan the plastic box, positioned relative to the box.",
            "modelname": "024_scanner"
        },
        "self.plasticbox": {
            "name": "plasticbox",
            "description": "The plastic box to be scanned by the scanner.",
            "modelname": "062_plasticbox"
        },
        "self.left_object_target_pose": {
            "name": "left_object_target_pose",
            "description": "The target pose for placing the plastic box when using the left arm.",
            "modelname": None
        },
        "self.right_object_target_pose": {
            "name": "right_object_target_pose",
            "description": "The target pose for placing the plastic box when using the right arm.",
            "modelname": None
        }
    }
}


SHAKE_BOTTLE_068_BOXDRINK = {
    "task_name": "shake_bottle_068_boxdrink",
    "task_description": "Grasp the boxdrink bottle with the appropriate arm based on its position, lift it up while rotating to target orientation, then perform a shaking motion by alternating between two different orientations three times, and finally return to the original grasp orientation.",
    "current_code": '''
        class shake_bottle_068_boxdrink(Base_Task):
            def setup_demo(self, is_test=False, **kwags):
                super()._init_task_env_(**kwags)

            def load_actors(self):
                self.id_list = [i for i in range(20)]
                self.bottle_id = np.random.choice(self.id_list)
                self.boxdrink = create_actor(
                    scene=self,
                    pose=rand_pos,
                    modelname="068_boxdrink",
                    convex=True,
                    model_id=0,
                )
                self.boxdrink.set_mass(0.01)
                self.add_prohibit_area(self.boxdrink, padding=0.05)

            def play_once(self):
                arm_tag = ArmTag("right" if self.boxdrink.get_pose().p[0] > 0 else "left")
                self.move(self.grasp_actor(self.boxdrink, arm_tag=arm_tag, pre_grasp_dis=0.1))
                target_quat = [0.707, 0, 0, 0.707]
                self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.1, quat=target_quat))
                quat1 = deepcopy(target_quat)
                quat2 = deepcopy(target_quat)
                y_rotation = t3d.euler.euler2quat(0, (np.pi / 8) * 7, 0)
                rotated_q = t3d.quaternions.qmult(y_rotation, quat1)
                quat1 = [-rotated_q[1], rotated_q[0], rotated_q[3], -rotated_q[2]]
                y_rotation = t3d.euler.euler2quat(0, -7 * (np.pi / 8), 0)
                rotated_q = t3d.quaternions.qmult(y_rotation, quat2)
                quat2 = [-rotated_q[1], rotated_q[0], rotated_q[3], -rotated_q[2]]
                for _ in range(3):
                    self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.05, quat=quat1))
                    self.move(self.move_by_displacement(arm_tag=arm_tag, z=-0.05, quat=quat2))
                self.move(self.move_by_displacement(arm_tag=arm_tag, quat=target_quat))
                self.info["info"] = {
                    "{A}": f"001_bottle/base{self.bottle_id}",
                    "{a}": str(arm_tag),
                }
                return self.info

            def check_success(self):
                bottle_pose = self.boxdrink.get_pose().p
                return bottle_pose[2] > 0.8 + self.table_z_bias
    ''',
    "actor_list": {
        "self.boxdrink": {
            "name": "boxdrink",
            "description": "The boxdrink bottle that needs to be grasped and shaken.",
            "modelname": "068_boxdrink"
        },
        "self.bottle_id": {
            "name": "bottle_id",
            "description": "Randomly selected ID for the bottle from a list of 20 possible IDs.",
            "modelname": None
        },
        "self.id_list": {
            "name": "id_list",
            "description": "List of 20 IDs used for randomly selecting the bottle ID.",
            "modelname": None
        }
    }
}


SHAKE_BOTTLE_071_CAN = {
    "task_name": "shake_bottle_071_can",
    "task_description": "Grasp the can with the appropriate arm based on its position, lift it up while rotating to target orientation, then perform a shaking motion by alternating between two different orientations three times, and finally return to the original grasp orientation.",
    "current_code": '''
        class shake_bottle_071_can(Base_Task):
            def setup_demo(self, is_test=False, **kwags):
                super()._init_task_env_(**kwags)

            def load_actors(self):
                self.id_list = [i for i in range(20)]
                rand_pos = rand_pose(
                    xlim=[-0.15, 0.15],
                    ylim=[-0.15, -0.05],
                    zlim=[0.785],
                    qpos=[0, 0, 1, 0],
                    rotate_rand=True,
                    rotate_lim=[0, 0, np.pi / 4],
                )
                while abs(rand_pos.p[0]) < 0.1:
                    rand_pos = rand_pose(
                        xlim=[-0.15, 0.15],
                        ylim=[-0.15, -0.05],
                        zlim=[0.785],
                        qpos=[0, 0, 1, 0],
                        rotate_rand=True,
                        rotate_lim=[0, 0, np.pi / 4],
                    )
                self.bottle_id = np.random.choice(self.id_list)
                self.can = create_actor(
                    scene=self,
                    pose=rand_pos,
                    modelname="071_can",
                    convex=True,
                    model_id=0,
                )
                self.can.set_mass(0.01)
                self.add_prohibit_area(self.can, padding=0.05)

            def play_once(self):
                arm_tag = ArmTag("right" if self.can.get_pose().p[0] > 0 else "left")
                self.move(self.grasp_actor(self.can, arm_tag=arm_tag, pre_grasp_dis=0.1))
                target_quat = [0.707, 0, 0, 0.707]
                self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.1, quat=target_quat))
                quat1 = deepcopy(target_quat)
                quat2 = deepcopy(target_quat)
                y_rotation = t3d.euler.euler2quat(0, (np.pi / 8) * 7, 0)
                rotated_q = t3d.quaternions.qmult(y_rotation, quat1)
                quat1 = [-rotated_q[1], rotated_q[0], rotated_q[3], -rotated_q[2]]
                y_rotation = t3d.euler.euler2quat(0, -7 * (np.pi / 8), 0)
                rotated_q = t3d.quaternions.qmult(y_rotation, quat2)
                quat2 = [-rotated_q[1], rotated_q[0], rotated_q[3], -rotated_q[2]]
                for _ in range(3):
                    self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.05, quat=quat1))
                    self.move(self.move_by_displacement(arm_tag=arm_tag, z=-0.05, quat=quat2))
                self.move(self.move_by_displacement(arm_tag=arm_tag, quat=target_quat))
                self.info["info"] = {
                    "{A}": f"001_bottle/base{self.bottle_id}",
                    "{a}": str(arm_tag),
                }
                return self.info

            def check_success(self):
                bottle_pose = self.can.get_pose().p
                return bottle_pose[2] > 0.8 + self.table_z_bias
    ''',
    "actor_list": {
        "self.can": {
            "name": "can",
            "description": "The can that needs to be grasped and shaken.",
            "modelname": "071_can"
        },
        "self.bottle_id": {
            "name": "bottle_id",
            "description": "Randomly selected bottle identifier from the id list.",
            "modelname": None
        },
        "self.id_list": {
            "name": "id_list",
            "description": "List of IDs for potential bottle selection.",
            "modelname": None
        }
    }
}


SHAKE_BOTTLE_115_PERFUME = {
    "task_name": "shake_bottle_115_perfume",
    "task_description": "Grasp the perfume bottle with the appropriate arm based on its position, lift it up while rotating to target orientation, then perform a shaking motion by alternating between two orientations three times, and finally return to the original grasp orientation.",
    "current_code": '''
        class shake_bottle_115_perfume(Base_Task):
            def setup_demo(self, is_test=False, **kwags):
                super()._init_task_env_(**kwags)

            def load_actors(self):
                self.id_list = [i for i in range(20)]
                self.bottle_id = np.random.choice(self.id_list)
                self.perfume = create_actor(
                    scene=self,
                    pose=rand_pos,
                    modelname="115_perfume",
                    convex=True,
                    model_id=0,
                )
                self.perfume.set_mass(0.01)
                self.add_prohibit_area(self.perfume, padding=0.05)

            def play_once(self):
                arm_tag = ArmTag("right" if self.perfume.get_pose().p[0] > 0 else "left")
                self.move(self.grasp_actor(self.perfume, arm_tag=arm_tag, pre_grasp_dis=0.1))
                target_quat = [0.707, 0, 0, 0.707]
                self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.1, quat=target_quat))
                quat1 = deepcopy(target_quat)
                quat2 = deepcopy(target_quat)
                y_rotation = t3d.euler.euler2quat(0, (np.pi / 8) * 7, 0)
                rotated_q = t3d.quaternions.qmult(y_rotation, quat1)
                quat1 = [-rotated_q[1], rotated_q[0], rotated_q[3], -rotated_q[2]]
                y_rotation = t3d.euler.euler2quat(0, -7 * (np.pi / 8), 0)
                rotated_q = t3d.quaternions.qmult(y_rotation, quat2)
                quat2 = [-rotated_q[1], rotated_q[0], rotated_q[3], -rotated_q[2]]
                for _ in range(3):
                    self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.05, quat=quat1))
                    self.move(self.move_by_displacement(arm_tag=arm_tag, z=-0.05, quat=quat2))
                self.move(self.move_by_displacement(arm_tag=arm_tag, quat=target_quat))
                self.info["info"] = {
                    "{A}": f"001_bottle/base{self.bottle_id}",
                    "{a}": str(arm_tag),
                }
                return self.info

            def check_success(self):
                bottle_pose = self.perfume.get_pose().p
                return bottle_pose[2] > 0.8 + self.table_z_bias
    ''',
    "actor_list": {
        "self.perfume": {
            "name": "perfume",
            "description": "The perfume bottle that needs to be grasped and shaken.",
            "modelname": "115_perfume"
        },
        "self.bottle_id": {
            "name": "bottle_id",
            "description": "Randomly selected ID for the bottle from the id_list.",
            "modelname": None
        },
        "self.id_list": {
            "name": "id_list",
            "description": "List of IDs from 0 to 19 used for random bottle selection.",
            "modelname": None
        }
    }
}


SHAKE_BOTTLE_HORIZONTALLY_068_BOXDRINK = {
    "task_name": "shake_bottle_horizontally_068_boxdrink",
    "task_description": "Grasp the boxdrink bottle with the appropriate arm based on its position, lift it up, rotate it 90 degrees around the y-axis, then perform a horizontal shaking motion by rotating the bottle 157.5 degrees in opposite directions while moving up and down.",
    "current_code": '''
class shake_bottle_horizontally_068_boxdrink(Base_Task):
    def setup_demo(self, is_test=False, **kwags):
        super()._init_task_env_(**kwags)

    def load_actors(self):
        self.boxdrink = create_actor(
            scene=self,
            pose=rand_pos,
            modelname="068_boxdrink",
            convex=True,
            model_id=0,
        )
        self.boxdrink.set_mass(0.01)
        self.add_prohibit_area(self.boxdrink, padding=0.05)

    def play_once(self):
        arm_tag = ArmTag("right" if self.boxdrink.get_pose().p[0] > 0 else "left")
        self.move(self.grasp_actor(self.boxdrink, arm_tag=arm_tag, pre_grasp_dis=0.1))
        target_quat = [0.707, 0, 0, 0.707]
        self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.1, quat=target_quat))
        y_rotation = t3d.euler.euler2quat(0, (np.pi / 2), 0)
        rotated_q = t3d.quaternions.qmult(y_rotation, target_quat)
        target_quat = [-rotated_q[1], rotated_q[0], rotated_q[3], -rotated_q[2]]
        self.move(self.move_by_displacement(arm_tag=arm_tag, quat=target_quat))
        quat1 = deepcopy(target_quat)
        quat2 = deepcopy(target_quat)
        y_rotation = t3d.euler.euler2quat(0, (np.pi / 8) * 7, 0)
        rotated_q = t3d.quaternions.qmult(y_rotation, quat1)
        quat1 = [-rotated_q[1], rotated_q[0], rotated_q[3], -rotated_q[2]]
        y_rotation = t3d.euler.euler2quat(0, -7 * (np.pi / 8), 0)
        rotated_q = t3d.quaternions.qmult(y_rotation, quat2)
        quat2 = [-rotated_q[1], rotated_q[0], rotated_q[3], -rotated_q[2]]
        self.move(self.move_by_displacement(arm_tag=arm_tag, z=0., quat=quat1))
        self.move(self.move_by_displacement(arm_tag=arm_tag, z=-0.03, quat=quat2))
        for _ in range(2):
            self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.05, quat=quat1))
            self.move(self.move_by_displacement(arm_tag=arm_tag, z=-0.05, quat=quat2))
        self.move(self.move_by_displacement(arm_tag=arm_tag, quat=target_quat))
        return self.info

    def check_success(self):
        bottle_pose = self.boxdrink.get_pose().p
        return bottle_pose[2] > 0.8 + self.table_z_bias
    ''',
    "actor_list": {
        "self.boxdrink": {
            "name": "boxdrink",
            "description": "The boxdrink bottle that needs to be grasped and shaken horizontally.",
            "modelname": "068_boxdrink"
        },
        "arm_tag": {
            "name": "arm_tag",
            "description": "The arm used for grasping and shaking the bottle, determined by the bottle's position.",
            "modelname": None
        }
    }
}


SHAKE_BOTTLE_HORIZONTALLY_071_CAN = {
    "task_name": "shake_bottle_horizontally_071_can",
    "task_description": "Grasp the can with the appropriate arm based on its position, lift it up, rotate it 90 degrees around the y-axis, then perform a horizontal shaking motion by alternating between two opposite rotations while moving up and down.",
    "current_code": '''
        class shake_bottle_horizontally_071_can(Base_Task):
            def setup_demo(self, is_test=False, **kwags):
                super()._init_task_env_(**kwags)

            def load_actors(self):
                self.id_list = [i for i in range(20)]
                rand_pos = rand_pose(
                    xlim=[-0.15, 0.15],
                    ylim=[-0.15, -0.05],
                    zlim=[0.785],
                    qpos=[0, 0, 1, 0],
                    rotate_rand=True,
                    rotate_lim=[0, 0, np.pi / 4],
                )
                while abs(rand_pos.p[0]) < 0.1:
                    rand_pos = rand_pose(
                        xlim=[-0.15, 0.15],
                        ylim=[-0.15, -0.05],
                        zlim=[0.785],
                        qpos=[0, 0, 1, 0],
                        rotate_rand=True,
                        rotate_lim=[0, 0, np.pi / 4],
                    )
                self.bottle_id = np.random.choice(self.id_list)
                self.can = create_actor(
                    scene=self,
                    pose=rand_pos,
                    modelname="071_can",
                    convex=True,
                    model_id=0,
                )
                self.can.set_mass(0.01)
                self.add_prohibit_area(self.can, padding=0.05)

            def play_once(self):
                arm_tag = ArmTag("right" if self.can.get_pose().p[0] > 0 else "left")
                self.move(self.grasp_actor(self.can, arm_tag=arm_tag, pre_grasp_dis=0.1))
                target_quat = [0.707, 0, 0, 0.707]
                self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.1, quat=target_quat))
                y_rotation = t3d.euler.euler2quat(0, (np.pi / 2), 0)
                rotated_q = t3d.quaternions.qmult(y_rotation, target_quat)
                target_quat = [-rotated_q[1], rotated_q[0], rotated_q[3], -rotated_q[2]]
                self.move(self.move_by_displacement(arm_tag=arm_tag, quat=target_quat))
                quat1 = deepcopy(target_quat)
                quat2 = deepcopy(target_quat)
                y_rotation = t3d.euler.euler2quat(0, (np.pi / 8) * 7, 0)
                rotated_q = t3d.quaternions.qmult(y_rotation, quat1)
                quat1 = [-rotated_q[1], rotated_q[0], rotated_q[3], -rotated_q[2]]
                y_rotation = t3d.euler.euler2quat(0, -7 * (np.pi / 8), 0)
                rotated_q = t3d.quaternions.qmult(y_rotation, quat2)
                quat2 = [-rotated_q[1], rotated_q[0], rotated_q[3], -rotated_q[2]]
                self.move(self.move_by_displacement(arm_tag=arm_tag, z=0., quat=quat1))
                self.move(self.move_by_displacement(arm_tag=arm_tag, z=-0.03, quat=quat2))
                for _ in range(2):
                    self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.05, quat=quat1))
                    self.move(self.move_by_displacement(arm_tag=arm_tag, z=-0.05, quat=quat2))
                self.move(self.move_by_displacement(arm_tag=arm_tag, quat=target_quat))
                self.info["info"] = {
                    "{A}": f"001_bottle/base{self.bottle_id}",
                    "{a}": str(arm_tag),
                }
                return self.info

            def check_success(self):
                bottle_pose = self.can.get_pose().p
                return bottle_pose[2] > 0.8 + self.table_z_bias
    ''',
    "actor_list": {
        "self.can": {
            "name": "can",
            "description": "The can that is grasped and shaken horizontally.",
            "modelname": "071_can"
        },
        "self.bottle_id": {
            "name": "bottle_id",
            "description": "The randomly selected bottle identifier from the id list.",
            "modelname": None
        },
        "self.id_list": {
            "name": "id_list",
            "description": "List of IDs for potential bottle selection.",
            "modelname": None
        }
    }
}


SHAKE_BOTTLE_HORIZONTALLY_115_PERFUME = {
    "task_name": "shake_bottle_horizontally_115_perfume",
    "task_description": "Grasp a perfume bottle, lift it up, rotate it 90 degrees around the y-axis, then perform horizontal shaking motions by rotating the bottle 157.5 degrees clockwise and counter-clockwise while moving up and down.",
    "current_code": '''
class shake_bottle_horizontally_115_perfume(Base_Task):
    def setup_demo(self, is_test=False, **kwags):
        super()._init_task_env_(**kwags)

    def load_actors(self):
        self.perfume = create_actor(
            scene=self,
            pose=rand_pos,
            modelname="115_perfume",
            convex=True,
            model_id=0,
        )
        self.perfume.set_mass(0.01)
        self.add_prohibit_area(self.perfume, padding=0.05)

    def play_once(self):
        arm_tag = ArmTag("right" if self.perfume.get_pose().p[0] > 0 else "left")
        self.move(self.grasp_actor(self.perfume, arm_tag=arm_tag, pre_grasp_dis=0.1))
        target_quat = [0.707, 0, 0, 0.707]
        self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.1, quat=target_quat))
        y_rotation = t3d.euler.euler2quat(0, (np.pi / 2), 0)
        rotated_q = t3d.quaternions.qmult(y_rotation, target_quat)
        target_quat = [-rotated_q[1], rotated_q[0], rotated_q[3], -rotated_q[2]]
        self.move(self.move_by_displacement(arm_tag=arm_tag, quat=target_quat))
        quat1 = deepcopy(target_quat)
        quat2 = deepcopy(target_quat)
        y_rotation = t3d.euler.euler2quat(0, (np.pi / 8) * 7, 0)
        rotated_q = t3d.quaternions.qmult(y_rotation, quat1)
        quat1 = [-rotated_q[1], rotated_q[0], rotated_q[3], -rotated_q[2]]
        y_rotation = t3d.euler.euler2quat(0, -7 * (np.pi / 8), 0)
        rotated_q = t3d.quaternions.qmult(y_rotation, quat2)
        quat2 = [-rotated_q[1], rotated_q[0], rotated_q[3], -rotated_q[2]]
        self.move(self.move_by_displacement(arm_tag=arm_tag, z=0., quat=quat1))
        self.move(self.move_by_displacement(arm_tag=arm_tag, z=-0.03, quat=quat2))
        for _ in range(2):
            self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.05, quat=quat1))
            self.move(self.move_by_displacement(arm_tag=arm_tag, z=-0.05, quat=quat2))
        self.move(self.move_by_displacement(arm_tag=arm_tag, quat=target_quat))
        return self.info

    def check_success(self):
        bottle_pose = self.perfume.get_pose().p
        return bottle_pose[2] > 0.8 + self.table_z_bias
    ''',
    "actor_list": {
        "self.perfume": {
            "name": "perfume",
            "description": "The perfume bottle that needs to be grasped and shaken horizontally.",
            "modelname": "115_perfume"
        },
        "self.bottle_id": {
            "name": "bottle_id",
            "description": "The ID of the bottle selected from the available id list.",
            "modelname": None
        },
        "self.id_list": {
            "name": "id_list",
            "description": "List of available IDs for bottle selection.",
            "modelname": None
        }
    }
}


STAMP_SEAL_111_CALLBELL = {
    "task_name": "stamp_seal_111_callbell",
    "task_description": "Grasp the seal (callbell) with the appropriate arm based on its position, lift it up, and place it precisely on the colored target box. The task involves positioning the seal accurately on the target location.",
    "current_code": '''
        class stamp_seal_111_callbell(Base_Task):
            def load_actors(self):
                self.callbell = create_actor(scene=self, pose=rand_pos, modelname="111_callbell", convex=True, model_id=0)
                self.target = create_visual_box(scene=self, pose=target_rand_pose, half_size=[0.035, 0.035, 0.0005], color=self.color_value, name="box")
            
            def play_once(self):
                arm_tag = ArmTag("right" if self.callbell.get_pose().p[0] > 0 else "left")
                self.move(self.grasp_actor(self.callbell, arm_tag=arm_tag, pre_grasp_dis=0.1, contact_point_id=[4, 5, 6, 7]))
                self.move(self.move_by_displacement(arm_tag=arm_tag, z=0.05))
                self.move(self.place_actor(self.callbell, arm_tag=arm_tag, target_pose=self.target.get_pose(), pre_dis=0.1, constrain="auto"))
        ''',
    "actor_list": {
        "self.callbell": {
            "name": "callbell",
            "description": "The seal object that needs to be grasped and placed on the target.",
            "modelname": "111_callbell"
        },
        "self.target": {
            "name": "target",
            "description": "The colored visual box that serves as the target placement location for the seal.",
            "modelname": None
        },
        "self.color_name": {
            "name": "color_name",
            "description": "The randomly selected color name for the target box.",
            "modelname": None
        },
        "self.seal_id": {
            "name": "seal_id",
            "description": "The randomly selected seal identifier from available options.",
            "modelname": None
        }
    }
}
