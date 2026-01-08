task_specific_prompts = {
            # --- Manipulation & Adjustments ---
            "adjust_bottle": "Verify: Is the bottle standing upright and stable on the table? It should not be tipped over.",
            "shake_bottle": "Verify: Is the bottle being held securely by the robot gripper, or placed upright? It should not be dropped.",
            "shake_bottle_horizontally": "Verify: Is the bottle held securely? Ensure it has not fallen.",
            "rotate_qrcode": "Verify: Is the object with the QR code visible and facing towards the camera or in a new orientation?",
            
            # --- Tools & Interaction ---
            "beat_block_hammer": "Verify: Is the hammer being held by the gripper or resting near the block? It should not be dropped on the floor.",
            "beat_block_hammer_long": "Verify: Is the hammer held securely or resting near the target block?",
            "grab_roller": "Verify: Is the roller tool successfully grasped by the robot gripper?",
            "stamp_seal": "Verify: Is the stamp/seal standing upright on the surface? It should not be lying on its side.",
            "press_stapler": "Verify: Is the robotic arm pressing down on the top of the stapler?",
            "scan_object": "Verify: Is the object being held up or positioned in front of the scanning device?",

            # --- Buttons & Switches ---
            "click_alarmclock": "Verify: Is the robot gripper touching or hovering directly over the button of the alarm clock?",
            "click_bell": "Verify: Is the robot gripper touching the top of the service bell?",
            "turn_switch": "Verify: Is the switch toggled or is the gripper interacting with the switch mechanism?",

            # --- Stacking & Blocks ---
            "stack_blocks_two": "Verify: Are there two blocks stacked vertically? The top block must be balanced on the bottom one.",
            "stack_blocks_three": "Verify: Are there three blocks stacked vertically in a tower? The tower should not be collapsed.",
            "blocks_ranking_rgb": "Verify: Are the colored blocks arranged in a specific line or order on the table?",
            "blocks_ranking_size": "Verify: Are the blocks arranged by size on the table?",
            "handover_block": "Verify: Has the block been successfully transferred from one gripper to the other, or placed in the target zone?",

            # --- Containers & Bins ---
            "dump_bin_bigbin": "Verify: Is the smaller bin tilted over the larger bin, or has the content been emptied into the big bin?",
            "put_bottles_dustbin": "Verify: Are the bottles inside the dustbin? They should not be on the floor outside.",
            "place_object_basket": "Verify: Is the object completely inside the basket? It should not be hanging on the rim.",
            "place_object_basket_original": "Verify: Is the target object resting inside the basket?",
            "place_bread_basket": "Verify: Is the bread placed inside the basket?",
            "place_can_basket": "Verify: Is the can placed inside the basket?",
            
            # --- Kitchen & Appliances ---
            "open_microwave": "Verify: Is the microwave door wide open?",
            "open_laptop": "Verify: Is the laptop lid open with the screen visible? It should not be closed.",
            "lift_pot": "Verify: Is the pot lifted off the surface and held in the air by the gripper?",
            "place_bread_skillet": "Verify: Is the bread lying inside the frying pan (skillet)?",
            "place_burger_fries": "Verify: Are the burger and fries placed together on the serving area or plate?",
            "hanging_mug": "Verify: Is the mug hanging on the rack hook by its handle? It should not be on the table.",
            "place_empty_cup": "Verify: Is the cup placed upright on the coaster or table? It should not be tipped over.",
            "place_container_plate": "Verify: Is the food container placed on top of the plate?",

            # --- Placing Items (Specific Locations) ---
            "place_mouse_pad": "Verify: Is the computer mouse resting on top of the mouse pad?",
            "place_mouse_pad_original": "Verify: Is the mouse on the pad?",
            "move_stapler_pad": "Verify: Is the stapler resting on top of the pad?",
            "move_pillbottle_pad": "Verify: Is the pill bottle standing upright on the target pad?",
            "place_phone_stand": "Verify: Is the phone resting on the phone stand?",
            "place_fan": "Verify: Is the small fan standing upright on the table?",
            "place_object_scale": "Verify: Is the object resting on top of the weighing scale?",
            "place_object_stand": "Verify: Is the object placed securely on the stand?",
            "put_object_cabinet": "Verify: Is the object placed inside the cabinet shelf?",

            # --- Moving & Sorting ---
            "move_playingcard_away": "Verify: Has the playing card been moved to a new location away from its start point?",
            "move_can_pot": "Verify: Is the can placed inside the pot?",
            "pick_diverse_bottles": "Verify: Is the bottle successfully lifted and held by the gripper?",
            "pick_dual_bottles": "Verify: Are both bottles grasped or manipulated successfully?",
            
            # --- Shoes ---
            "place_shoe": "Verify: Is the shoe placed upright on the target area?",
            "place_dual_shoes": "Verify: Are both shoes placed neatly next to each other?",

            # --- Generic / Abstract ---
            "place_a2b_left": "Verify: Is the target object placed successfully at the location on the left side?",
            "place_a2b_right": "Verify: Is the target object placed successfully at the location on the right side?",
            "place_cans_plasticbox": "Verify: Are the cans inside the plastic box?",
            "handover_mic": "Verify: Is the microphone transferred or held securely?"
        }