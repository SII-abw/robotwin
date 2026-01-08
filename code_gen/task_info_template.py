# All variable names for task information must be in uppercase.

# Template of Task Information:
"""
TASK_NAME = {
    "task_name": "task_name",                # Name of the task
    "task_description": "...",               # Detailed description of the task
    "current_code": '''
                class gpt_{task_name}({task_name}):
                    def play_once(self):
                        pass
                '''                          # Code template to be completed
    "actor_list": {                          # List of involved objects; can be a dictionary or a simple list
        "self.object1": {
            "name": "object1",               # Object name
            "description": "...",            # Description of the object
            "modelname": "model_name"        # Name of the 3D model representing the object
        },
        "self.object2": {
            "name": "object2",
            "description": "...",
            "modelname": "model_name"
        },
        # ... more objects
    },
    # Alternatively, the actor_list can be a simple list:
    # "actor_list": ["self.object1", "self.object2", ...],
    # To make Code Generation easier, the actor_list also includes some pose like target pose or middle pose, this is optional and dont have modelname.
}
"""


################## Short Tasks ##################
# Auto-generated task info file

MOVE_STAPLER_PAD_052_DUMBBELL = {
    "task_name": "move_stapler_pad_052_dumbbell",
    "task_description": "Move a dumbbell to a colored pad. First, determine which arm to use based on the dumbbell's position (right arm if on positive x, left otherwise). Then grasp the dumbbell, lift it up, and place it on the target pad with alignment constraint.",
    "current_code": """
                class gpt_move_stapler_pad_052_dumbbell(move_stapler_pad_052_dumbbell):
                    def play_once(self):
                        pass
    """,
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
    "current_code": """
                class gpt_pick_dual_bottles_115_perfume(pick_dual_bottles_115_perfume):
                    def play_once(self):
                        pass
    """,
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
    "current_code": """
                class gpt_place_bread_basket_006_hamburg(place_bread_basket_006_hamburg):
                    def play_once(self):
                        pass
    """,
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
    "current_code": """
                class gpt_place_bread_basket_035_apple(place_bread_basket_035_apple):
                    def play_once(self):
                        pass
    """,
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
    "current_code": """
                class gpt_place_bread_basket_062_plasticbox(place_bread_basket_062_plasticbox):
                    def play_once(self):
                        pass
    """,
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
    "current_code": """
                class gpt_place_bread_skillet_006_hamburg(place_bread_skillet_006_hamburg):
                    def play_once(self):
                        pass
    """,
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
    "current_code": """
                class gpt_place_bread_skillet_035_apple(place_bread_skillet_035_apple):
                    def play_once(self):
                        pass
    """,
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
    "current_code": """
                class gpt_place_bread_skillet_052_dumbbell(place_bread_skillet_052_dumbbell):
                    def play_once(self):
                        pass
    """,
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
    "current_code": """
                class gpt_place_bread_skillet_073_rubikscube(place_bread_skillet_073_rubikscube):
                    def play_once(self):
                        pass
    """,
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
    "current_code": """
                class gpt_place_cans_plasticbox_001_bottle(place_cans_plasticbox_001_bottle):
                    def play_once(self):
                        pass
    """,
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
    "current_code": """
                class gpt_place_cans_plasticbox_115_perfume(place_cans_plasticbox_115_perfume):
                    def play_once(self):
                        pass
    """,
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
    "current_code": """
                class gpt_place_empty_cup_008_tray(place_empty_cup_008_tray):
                    def play_once(self):
                        pass
    """,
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
    "current_code": """
                class gpt_place_fan_024_scanner(place_fan_024_scanner):
                    def play_once(self):
                        pass
    """,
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
    "current_code": """
                class gpt_place_fan_077_phone(place_fan_077_phone):
                    def play_once(self):
                        pass
    """,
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
    "current_code": """
                class gpt_place_fan_092_notebook(place_fan_092_notebook):
                    def play_once(self):
                        pass
    """,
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
    "current_code": """
                class gpt_place_mouse_pad_048_stapler(place_mouse_pad_048_stapler):
                    def play_once(self):
                        pass
    """,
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
    "current_code": """
                class gpt_place_mouse_pad_077_phone(place_mouse_pad_077_phone):
                    def play_once(self):
                        pass
    """,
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
    "current_code": """
                class gpt_place_mouse_pad_079_remotecontrol(place_mouse_pad_079_remotecontrol):
                    def play_once(self):
                        pass
    """,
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
    "current_code": """
                class gpt_put_bottles_dustbin_001_bottle(put_bottles_dustbin_001_bottle):
                    def play_once(self):
                        pass
    """,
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
    "current_code": """
                class gpt_rotate_qrcode_052_dumbbell(rotate_qrcode_052_dumbbell):
                    def play_once(self):
                        pass
    """,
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
    "current_code": """
                class gpt_rotate_qrcode_062_plasticbox(rotate_qrcode_062_plasticbox):
                    def play_once(self):
                        pass
    """,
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

ADJUST_BOTTLE_115_PERFUME = {
    "task_name": "adjust_bottle_115_perfume",
    "task_description": "Adjust the position of a perfume bottle based on its initial orientation. If the bottle has a specific quaternion pose (qpose_tag=1), use the right arm to move it to the right target pose; otherwise, use the left arm to move it to the left target pose. The task involves grasping the bottle, lifting it, and placing it at the designated target location.",
    "current_code": """
                class gpt_adjust_bottle_115_perfume(adjust_bottle_115_perfume):
                    def play_once(self):
                        pass
    """,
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
    "current_code": """
                class gpt_move_can_pot_001_bottle(move_can_pot_001_bottle):
                    def play_once(self):
                        pass
    """,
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
    "current_code": """
                class gpt_move_can_pot_068_boxdrink(move_can_pot_068_boxdrink):
                    def play_once(self):
                        pass
    """,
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
    "current_code": """
                class gpt_move_can_pot_071_can(move_can_pot_071_can):
                    def play_once(self):
                        pass
    """,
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
    "current_code": """
                class gpt_move_can_pot_115_perfume(move_can_pot_115_perfume):
                    def play_once(self):
                        pass
    """,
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
    "current_code": """
                class gpt_move_pillbottle_pad_001_bottle(move_pillbottle_pad_001_bottle):
                    def play_once(self):
                        pass
    """,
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
    "current_code": """
                class gpt_move_pillbottle_pad_021_cup(move_pillbottle_pad_021_cup):
                    def play_once(self):
                        pass
    """,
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
    "current_code": """
                class gpt_move_pillbottle_pad_115_perfume(move_pillbottle_pad_115_perfume):
                    def play_once(self):
                        pass
    """,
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
    "current_code": """
                class gpt_move_playingcard_away_048_stapler(move_playingcard_away_048_stapler):
                    def play_once(self):
                        pass
    """,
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
    "current_code": """
                class gpt_move_playingcard_away_057_toycar(move_playingcard_away_057_toycar):
                    def play_once(self):
                        pass
    """,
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
    "current_code": """
                class gpt_move_playingcard_away_058_markpen(move_playingcard_away_058_markpen):
                    def play_once(self):
                        pass
    """,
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
    "current_code": """
                class gpt_move_playingcard_away_073_rubikscube(move_playingcard_away_073_rubikscube):
                    def play_once(self):
                        pass
    """,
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
    "current_code": """
                class gpt_move_playingcard_away_077_phone(move_playingcard_away_077_phone):
                    def play_once(self):
                        pass
    """,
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
    "current_code": """
                class gpt_move_playingcard_away_079_remotecontrol(move_playingcard_away_079_remotecontrol):
                    def play_once(self):
                        pass
    """,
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

ROTATE_QRCODE_073_RUBIKSCUBE = {
    "task_name": "rotate_qrcode_073_rubikscube",
    "task_description": "Pick up the Rubik's cube with the appropriate arm based on its position, lift it vertically, and place it at the target position with proper orientation alignment.",
    "current_code": """
                class gpt_rotate_qrcode_073_rubikscube(rotate_qrcode_073_rubikscube):
                    def play_once(self):
                        pass
    """,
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
    "current_code": """
                class gpt_scan_object_062_plasticbox(scan_object_062_plasticbox):
                    def play_once(self):
                        pass
    """,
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
    "current_code": """
                class gpt_shake_bottle_068_boxdrink(shake_bottle_068_boxdrink):
                    def play_once(self):
                        pass
    """,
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
    "current_code": """
                class gpt_shake_bottle_071_can(shake_bottle_071_can):
                    def play_once(self):
                        pass
    """,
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
    "current_code": """
                class gpt_shake_bottle_115_perfume(shake_bottle_115_perfume):
                    def play_once(self):
                        pass
    """,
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
    "current_code": """
                class gpt_shake_bottle_horizontally_068_boxdrink(shake_bottle_horizontally_068_boxdrink):
                    def play_once(self):
                        pass
    """,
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
    "current_code": """
                class gpt_shake_bottle_horizontally_071_can(shake_bottle_horizontally_071_can):
                    def play_once(self):
                        pass
    """,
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
    "current_code": """
                class gpt_shake_bottle_horizontally_115_perfume(shake_bottle_horizontally_115_perfume):
                    def play_once(self):
                        pass
    """,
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
    "current_code": """
                class gpt_stamp_seal_111_callbell(stamp_seal_111_callbell):
                    def play_once(self):
                        pass
    """,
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

################## Known Tasks ##################
# These tasks are used to debug and iterate on prompt design.
# Prompt instructions have been specifically adjusted for them.
PICK_AND_PLACE_CODE_EXAMPLE = """
    def play_once(self):
        PLACEHOLDER= None
        #object to pick and place, you need change PLACEHOLDER to the actual object variable in the task
        tgt_object=PLACEHOLDER
        pre_grasp_dis=PLACEHOLDER
        grasp_dis=PLACEHOLDER
        contract_point_id_grasp=PLACEHOLDER
        move_by_displacement_z=PLACEHOLDER
        target=PLACEHOLDER
        target_func_point_id=PLACEHOLDER
        functional_point_id=PLACEHOLDER
        place_pre_dis=PLACEHOLDER
        place_dis=PLACEHOLDER

        # don't change any code below this line,only need to change PLACEHOLDER above
                        
        object_pose = tgt_object.get_pose().p
        target_pose = target.get_functional_point(target_func_point_id)
        # Select arm based on object's x position (right if positive, left if negative)
        self.arm_tag = ArmTag("right" if object_pose[0] > 0 else "left")

        # Grasp the object using selected arm with specific contact point
        self.move(
            self.grasp_actor(
                tgt_object,
                arm_tag=self.arm_tag,
                contact_point_id=contract_point_id_grasp,
                pre_grasp_dis=pre_grasp_dis,
                grasp_dis=grasp_dis,
            ))
        # Lift the object up along z-axis
        self.move(self.move_by_displacement(self.arm_tag, z=move_by_displacement_z, move_axis="arm"))

        # Place the object onto the functional point
        self.move(
            self.place_actor(
                tgt_object,
                target_pose=target_pose,
                arm_tag=self.arm_tag,
                pre_dis=place_pre_dis,
                dis=place_dis,
                functional_point_id=functional_point_id,
            ))
        # Move the arm up by 0.1m after placing
        self.move(self.move_by_displacement(self.arm_tag, z=0.1, move_axis="arm"))
"""

PICK_AND_PLACE_JSON={
    "tgt_object": None,
    "pre_grasp_dis":  None,
    "grasp_dis":  None,
    "contract_point_id_grasp":  None,
    "move_by_displacement_z":  None,
    "target":  None,
    "target_func_point_id":  None,
    "functional_point_id":  None,
    "place_pre_dis":  None,
    "place_dis":  None
}

BEAT_BLOCK_HAMMER = {
    "task_name": "beat_block_hammer",
    "task_description":
    "Pick up the hammer and use it to beat the block on the table once. The hammer is placed at a fixed position on the table, \
                        but the block is generated randomly on the table. If the block's x coordinate (dim 0) is greater than 0, use the right arm to grasp the hammer, \
                        else use the left arm. To beat the block, you should place the hammer on the block's functional point \
                        (i.e., use the place_actor API to align the hammer's contact point with the block's functional point). \
                        Note: You don't need to Lift the hammer after beating the block, and you don't need to open the gripper or return the arm to origin position.",
    "current_code": """
                class gpt_beat_block_hammer(beat_block_hammer):
                    def play_once(self):
                        pass
                """,
    "actor_list": {
        "self.hammer": {
            "name": "hammer",
            "description": "The hammer used to beat the block.",
            "modelname": "020_hammer"
        },
        "self.block": {
            "name": "block",
            "description": "The block that needs to be beaten by the hammer.",
            "modelname": "sapien-block1",
        }
    },
}

PICK_DUAL_BOTTLES_EASY = {
    "task_name": "pick_dual_bottles",
    "task_description":
    "Use both arms to simultaneously pick up the bottle1 and bottle2 and move them to the front target locations, \
                        with the bottle1 on the left and the bottle2 on the right.\
                        Note: You don't need to open gripper and don't put down the bottles at the end.",
    "current_code": """
                class gpt_pick_dual_bottles(pick_dual_bottles):
                    def play_once(self):
                        pass
                """,
    "actor_list": {
        "self.bottle1": {
            "name": "bottle1",
            "description": "The first bottle to be picked up, placed on the left side.",
            "modelname": "001_bottle",
        },
        "self.bottle2": {
            "name": "bottle2",
            "description": "The second bottle to be picked up, placed on the right side.",
            "modelname": "001_bottle",
        },
        "self.left_target_pose": {
            "name": "left_target_pose",
            "description": "The target pose for the left arm to place bottle1.",
            "modelname": None,
        },
        "self.right_target_pose": {
            "name": "right_target_pose",
            "description": "The target pose for the right arm to place bottle2.",
            "modelname": None,
        }
    },
}

PICK_DIVERSE_BOTTLES = {
    "task_name": "pick_diverse_bottles",
    "task_description":
    "Use both arms to simultaneously pick up the diverse bottles and move them to the front target locations, \
                        with the bottle1 on the left and the bottle2 on the right. No need to put the bottles down. In which the bottles may be lying down.\
                        Note: You don't need to open gripper and don't put down the bottles at the end.",
    "current_code": """
                class gpt_pick_diverse_bottles(pick_diverse_bottles):
                    def play_once(self):
                        pass
                """,
    "actor_list": {
        "self.bottle1": {
            "name": "bottle1",
            "description": "The first bottle to be picked up, placed on the left side.",
            "modelname": "001_bottle",
        },
        "self.bottle2": {
            "name": "bottle2",
            "description": "The second bottle to be picked up, placed on the right side.",
            "modelname": "001_bottle",
        },
        "self.left_target_pose": {
            "name": "left_target_pose",
            "description": "The target pose for the left arm to place bottle1.",
            "modelname": None,
        },
        "self.right_target_pose": {
            "name": "right_target_pose",
            "description": "The target pose for the right arm to place bottle2.",
            "modelname": None,
        }
    },
}

HANDOVER_BLOCK = {
    "task_name": "handover_block",
    "task_description":
    "There are two blocks on the desk. Use the left arm to grab the block and move it to the handover point, then use right arm to grab the block and open the gripper of left arm simutaniously.\
                        Use right arm move block on the target block.\
                        Note: You should first pass the block to the right gripper and close right gripper, then open the left gripper.",
    "current_code": """
                class gpt_handover_block(handover_block):
                    def play_once(self):
                        pass
                """,
    "actor_list": {
        "self.box": {
            "name": "box",
            "description": "The red long box that needs to be handed over.",
            "modelname": "sapien-block2",
        },
        "self.target_box": {
            "name": "target_box",
            "description": "The blue target box where the red box needs to be placed.",
            "modelname": "sapien-block1",
        },
        "self.block_middle_pose": {
            "name": "block_middle_pose",
            "description": "The middle pose where the block needs to be handed over.",
            "modelname": None,
        }
    },
}

STACK_BLOCKS_TWO = {
    "task_name": "stack_blocks_two",
    "task_description":
    "Use the gripper to pick up block1 and move block 1 to the target position. Then pick up block 2 and place it on the block 1.\
                        If block1's x coordinate (dim 0) is greater than 0, use right arm to stack the block1, else use the left arm, and same for the block2.\
                        Note: You need to call the get_avoid_collision_pose function to avoid collisions when the left and right arms move alternately. \
                              For example, if the previous action uses the left arm and the next action uses the right arm, you need to move the left arm after release gripper to avoid collisions, vice versa.\
                              The pre-dis of stacked blocks may be smaller.",
    "current_code": """
                class gpt_stack_blocks_two(stack_blocks_two):
                    def play_once(self):
                        pass
                """,
    "actor_list": {
        "self.block1": {
            "name": "block1",
            "description": "The first block to be stacked.",
            "modelname": "sapien-block1",
        },
        "self.block2": {
            "name": "block2",
            "description": "The second block to be stacked on top of the first block.",
            "modelname": "sapien-block1",
        },
        "self.block1_target_pose": {
            "name": "block1_target_pose",
            "description": "The target pose for the first block after stacking."
        }
    },
}

STACK_BLOCKS_THREE = {
    "task_name": "stack_blocks_three",
    "task_description":
    "Use the gripper to pick up block1 and move block 1 to the target position. Then pick up block 2 and place it on the block 1, and finally pick up\
                        block3 and place it on the block2.\
                        If block1's x coordinate (dim 0) is greater than 0, use right arm to stack the block1, else use the left arm. And same for the block2 and block3.\
                        Note: You need to call the get_avoid_collision_pose function to avoid collisions when the left and right arms move alternately. \
                              For example, if the previous action uses the left arm and the next action uses the right arm, you need to move the left arm after release gripper to avoid collisions, vice versa.\
                              The pre-dis of stacked blocks may be smaller.",
    "current_code": """
                class gpt_stack_blocks_three(stack_blocks_three):
                    def play_once(self):
                        pass
                """,
    "actor_list": {
        "self.block1": {
            "name": "block1",
            "description": "The first block to be stacked.",
            "modelname": "sapien-block1",
        },
        "self.block2": {
            "name": "block2",
            "description": "The second block to be stacked on top of the first block.",
            "modelname": "sapien-block1",
        },
        "self.block3": {
            "name": "block3",
            "description": "The third block to be stacked on top of the second block.",
            "modelname": "sapien-block1",
        },
        "self.block1_target_pose": {
            "name": "block1_target_pose",
            "description": "The target pose for the first block after stacking."
        }
    },
}

PLACE_CONTAINER_PLATE = {
    "task_name": "place_container_plate",
    "task_description":
    "Use both arms to pick up the container and place it in the plate. If the container's x coordinate (dim 0) is greater than 0, \
                        use right arm to grasp the right side of the container, then pick up the container and place it in the plate. \
                        Else use the left arm grasp the left side of the container, then pick up the container and place it in the plate.\
                        Note: You may need to close the jaws tightly to pick up the container.",
    "current_code": """
                class gpt_place_container_plate(place_container_plate):
                    def play_once(self):
                        pass
                """,
    "actor_list": {
        "self.container": {
            "name": "container",
            "description": "The container that needs to be placed in the plate.",
            "modelname": "002_bowl",
        },
        "self.plate": {
            "name": "plate",
            "description": "The plate where the container needs to be placed.",
            "modelname": "003_plate",
        }
    },
}

PLACE_EMPTY_CUP = {
    "task_name": "place_empty_cup",
    "task_description":
    "Use both arms to pick up the empty cup and place it on the coaster. If the cup's x coordinate (dim 0) is greater than 0, \
                        use right arm to grasp the cup, then pick up the cup and place it on the coaster,\
                        else use the left arm grasp the the cup, then pick up the cup and place it on the coaster.\
                        Note: You may need to close the jaws tightly to pick up the cup.\
                              Pre-dis for grabbing and placing cups may be smaller.\
                              The distance of lifting the cup may be smaller.",
    "current_code": """
                class gpt_place_empty_cup(place_empty_cup):
                    def play_once(self):
                        pass
                """,
    "actor_list": {
        "self.cup": {
            "name": "cup",
            "description": "The empty cup that needs to be placed on the coaster.",
            "modelname": "021_cup",
        },
        "self.coaster": {
            "name": "coaster",
            "description": "The coaster where the empty cup needs to be placed.",
            "modelname": "019_coaster",
        }
    },
}

PLACE_SHOE = {
    "task_name": "place_shoe",
    "task_description":
    "Pick up the shoe and place it on the target block. And the head of the shoe should be towards the left side.\
                        The shoe is randomly placed on the table, if the shoe's x coordinate (dim 0) is greater than 0, use right arm to grasp the shoe, \
                        else use the left arm grasp the shoe.",
    "current_code": PICK_AND_PLACE_CODE_EXAMPLE,
    "actor_list": {
        "self.shoe": {
            "name": "shoe",
            "description": "The shoe that needs to be placed on the target block.",
            "modelname": "041_shoe",
        },
        "self.target_block": {
            "name": "target_block",
            "description": "The target block where the shoe needs to be placed.",
            "modelname": "sapien-block1",
        }
    },
}

PLACE_DUAL_SHOES = {
    "task_name": "place_dual_shoes",
    "task_description":
    "Left shoe and right shoe are randomly generated on the desktop, one on the left and one on the right.\
                        Use left and right arms to pick up two shoes simultaneously. And put down them on the shoe box respectively.\
                        The head of the shoe should be towards the left side.\
                        Left shoe should be placed on the point0 of shoe box, and right shoe should be placed on the point1 of shoe box.\
                        Note: You may need to put the shoes in order to avoid left and right arm collisions.\
                              Avoiding collisions needs to be done before place shoes.\
                              Pre-dis for grabbing and placing shoes may be smaller.",
    "current_code": """
                class gpt_place_dual_shoes(place_dual_shoes):
                    def play_once(self):
                        pass
                """,
    "actor_list": {
        "self.left_shoe": {
            "name": "left_shoe",
            "description": "The left shoe that needs to be placed in the shoe box.",
            "modelname": "041_shoe",
        },
        "self.right_shoe": {
            "name": "right_shoe",
            "description": "The right shoe that needs to be placed in the shoe box.",
            "modelname": "041_shoe",
        },
        "self.shoe_box": {
            "name": "shoe_box",
            "description": "The shoe box where the shoes need to be placed.",
            "modelname": "007_shoe-box",
        },
        "self.right_shoe_middle_pose": {
            "name": "right_shoe_middle_pose",
            "description":
            "The middle pose for the right arm to place the right shoe, which is used to avoid collisions when placing the left shoes.",
            "modelname": None,
        }
    },
}


################## Generalization Test Tasks ##################
# These tasks are used to evaluate the generalization ability of the code generation.
# No task-specific prompt tuning has been applied to them.


ADJUST_BOTTLE = {
    "task_name": "adjust_bottle",
    "task_description": "Pick up the bottle on the table headup with the correct arm.\
                        Move the arm upward by 0.1 meters along z-axis, and place the bottle at target pose.\
                        Note: You should keep gripper closed when placing the bottle.",
    "current_code": """
                class gpt_adjust_bottle(adjust_bottle):
                    def play_once(self):
                        pass
                """,
    "actor_list": {
        "self.bottle": {
            "name": "bottle",
            "description": "The bottle should be picked up and placed at the target pose.",
            "modelname": "001_bottle"
        },
        "self.qpose_tag": {
            "name": "qpose_tag",
            "description": "A tag indicating which arm to use for picking up the bottle.\
                            0 means left arm, 1 means right arm.",
        },
        "self.left_target_pose": {
            "name": "left_target_pose",
            "description": "Target pose when use left arm to pick up the bottle.",
        },
        "self.right_target_pose": {
            "name": "right_target_pose",
            "description": "Target pose when use right arm to pick up the bottle.",
        }
    }
}

BLOCKS_RANKING_RGB= {
    "task_name": "blocks_ranking_rgb",
    "task_description": "Place the red block, green block, and blue block in the order of red, green, and blue from left to right, placing in a row.\
                        Pick and place each block to their target positions.\
                        Note: You should move end effector back to origin after placing each block to avoid collisions.\
                              You can place the red block, the green block, and the blue block in the order.",
    "current_code": """
                class gpt_blocks_ranking_rgb(blocks_ranking_rgb):
                    def play_once(self):
                        pass
                """,
    "actor_list": {
        "self.block1": {
            "name": "box",
            "description": "Red block that should be placed on the left side.",
            "modelname": "sapien-block1",
        },
        "self.block2": {
            "name": "box",
            "description": "Green block that should be placed in the middle.",
            "modelname": "sapien-block1",
        },
        "self.block3": {
            "name": "box",
            "description": "Blue block that should be placed on the right side.",
            "modelname": "sapien-block1",
        },
        "self.block1_target_pose": {
            "name": "target_pose",
            "description": "Target pose for the red block.",
        },
        "self.block2_target_pose": {
            "name": "target_pose",
            "description": "Target pose for the green block.",
        },
        "self.block3_target_pose": {
            "name": "target_pose",
            "description": "Target pose for the blue block.",
        }
    }
}

BLOCKS_RANKING_SIZE = {
    "task_name": "blocks_ranking_size",
    "task_description": "There are three blocks on the table, the color of the blocks is random, move the blocks to the center of the table, and arrange them from largest to smallest, from left to right.\
                        Pick and place each block to their target positions.\
                        Note: You should move end effector back to origin after placing each block to avoid collisions.\
                              You can place the smallest block, the middle block, and the largest block in the order.",
    "current_code": """
                class gpt_blocks_ranking_size(blocks_ranking_size):
                    def play_once(self):
                        pass
                """,
    "actor_list": {
        "self.block1": {
            "name": "box",
            "description": "The largest block that should be placed on the left side.",
            "modelname": "sapien-block1",
        },
        "self.block2": {
            "name": "box",
            "description": "The middle block that should be placed in the middle.",
            "modelname": "sapien-block1",
        },
        "self.block3": {
            "name": "box",
            "description": "The smallest block that should be placed on the right side.",
            "modelname": "sapien-block1",
        },
        "self.block1_target_pose": {
            "name": "target_pose",
            "description": "Target pose for the largest block.",
        },
        "self.block2_target_pose": {
            "name": "target_pose",
            "description": "Target pose for the middle block.",
        },
        "self.block3_target_pose": {
            "name": "target_pose",
            "description": "Target pose for the smallest block.",
        }
    }
}

CLICK_BELL = {
    "task_name": "click_bell",
    "task_description": "Click the bell's top center on the table.\
                        Move the top of bell's center and close gripper. And move the gripper down to touch the bell's top center.\
                        Note: You can change some API parameters to move above the bell's top center and close the gripper.\
                        You can use self.grasp_actor() to simulate the action of touch and click.\
                        self.grasp_actor() is only used to move the top center of the bell and close the gripper. So you must use same pre_grasp_dis and grasp_dis as the click_bell task.\
                        You don't need to lift the bell after clicking it, and you don't need to open the gripper or return the arm to origin position.",
    "current_code": """
                class gpt_click_bell(click_bell):
                    def play_once(self):
                        pass
                """,
    "actor_list": {
        "self.bell": {
            "name": "bell",
            "description": "The bell that needs to be clicked.",
            "modelname": "050_bell",
        }
    }
}

GRAB_ROLLER = {
    "task_name": "grab_roller",
    "task_description": "Use both arms to grab the roller on the table.\
                        Grasp the roller with both arms simultaneously at different contact points.\
                        And lift the roller upper by 0.15 meters by moving both arms upward simultaneously.",
    "current_code": """
                class gpt_grab_roller(grab_roller):
                    def play_once(self):
                        pass
                """,
    "actor_list": {
        "self.roller": {
            "name": "roller",
            "description": "The roller that needs to be grabbed.",
            "modelname": "102_roller",
        }
    }
}

LIFT_POT = {
    "task_name": "lift_pot",
    "task_description": "Use both arms to lift the pot.\
                        Grasp the pot with both arms at specified contact points. And lift the pot by moving both arms upper by 0.15 meters.\
                        Note: The pre_grasp_dis is very small when grasping the pot.",
    "current_code": """
                class gpt_lift_pot(lift_pot):
                    def play_once(self):
                        pass
                """,
    "actor_list": {
        "self.pot": {
            "name": "pot",
            "description": "The pot that needs to be lifted.",
            "modelname": "060_kitchenpot",
        }
    }
}

MOVE_CAN_POT = {
    "task_name": "move_can_pot",
    "task_description": "There is a can and a pot on the table. Use one arm to pick up the can and move it to beside the pot.\
                        Grasp the can, and move the can upward. Place the can near the pot at target pose.\
                        Note: You don't need to return the arm to origin position. ",
    "current_code": """
                class gpt_move_can_pot(move_can_pot):
                    def play_once(self):
                        pass
                """,
    "actor_list": {
        "self.can": {
            "name": "can",
            "description": "The can that needs to be moved to the pot.",
            "modelname": "105_sauce-can",
        },
        "self.pot": {
            "name": "pot",
            "description": "The pot at the center of the table.",
            "modelname": "060_kitchenpot",
        },
        "self.target_pose":{
            "name": "target_pose",
            "description": "The target pose where the can should be placed beside the pot.",
        }
    }
}

MOVE_PLAYINGCARD_AWAY = {
    "task_name": "move_playingcard_away",
    "task_description": "Use the arm to pick up the playing card and move it to left or right.\
                        Grasp the playing cards with specified arm, and then move the playing cards horizontally (right if right arm, left if left arm).\
                        Note: You should open gripper to release the playing cards after moving them.",
    "current_code": """
                class gpt_move_playingcard_away(move_playingcard_away):
                    def play_once(self):
                        pass
                """,
    "actor_list": {
        "self.playingcards": {
            "name": "playingcards",
            "description": "The playing cards that need to be moved to left or right.",
            "modelname": "081_playingcards",
        }
    }
}

MOVE_STAPLER_PAD = {
    "task_name": "move_stapler_pad",
    "task_description": "Use appropriate arm to move the stapler to a colored mat.\
                        Grasp the stapler with specified arm, and move the arm upward. Place the stapler at target pose with alignment constraint.",
    "current_code": """
                class gpt_move_stapler_pad(move_stapler_pad):
                    def play_once(self):
                        pass
                """,
    "actor_list": {
        "self.stapler": {
            "name": "stapler",
            "description": "The stapler that needs to be moved to the pad.",
            "modelname": "048_stapler",
        },
        "self.target_pose": {
            "name": "target",
            "description": "The target pose where the stapler should be placed on the pad."
        }
    }
}


CLICK_ALARMCLOCK = {
    "task_name": "click_alarmclock",
    "task_description": "Click the alarm clock's center of the top side button on the table.\
                        Move the top of bell's center and close gripper. And move the gripper down.\
                        Note: You can change some API parameters to move above the alarm clock's top center and close the gripper(grasp_actor).\
                        You can use self.grasp_actor() to simulate the action of touch and click",
    "current_code": """
                class gpt_click_alarmclock(click_alarmclock):
                    def play_once(self):
                        pass
                """,
    "actor_list": {
        "self.alarm": {
            "name": "alarm",
            "description": "The alarm clock that needs to be clicked.",
            "modelname": "046_alarm-clock",
        }
    }
}

DUMP_BIN_BIGBIN = {
    "task_name": "dump_bin_bigbin",
    "task_description": "Grab the small bin and pour the balls into the big bin.\
                        If the small bin is on the right side of the table, grasp the deskbin with right arm, and place the deskbin at middle pose.\
                        Then return right arm to origin while simultaneously grasping with left arm. If deskbin is on left side, directly grasp with left arm.\
                        Perform pouring actions 3 times.\
                        Note: The gripper should be closed when pouring the balls into the big bin.\
                        You should use self.delay(6) in the end of the task to wait for the pouring actions to complete.\
                        Don't use functional point for the deskbin, use self.place_actor() to place the deskbin at middle pose.",
    "current_code": """
                class gpt_dump_bin_bigbin(dump_bin_bigbin):
                    def play_once(self):
                        pass
                """,
    "actor_list": {
        "self.deskbin": {
            "name": "deskbin",
            "description": "The small bin that needs to be dumped into the big bin.",
            "modelname": "005_desk-bin",
        },
        "self.pour_actions": {
            "name": "pour_actions",
            "description": "The final actions for pouring the balls into the big bin, use self.move(self.pour_actions) to perform the pouring actions.",
            "modelname": None,
        },
        "self.middle_pose": {
            "name": "middle_pose",
            "description": "The middle pose where the deskbin should be placed before pouring.",
            "modelname": None,  # No specific model for this pose
        }
    }
}

HANDOVER_MIC = {
    "task_name": "handover_mic",
    "task_description": "Use one arm to grasp the microphone on the table and handover it to the other arm.\
                        Move the grasping arm to the microphone's position and grasp it. Move the handover arm to the middle position for handover. \
                        Move the handover arm to grasp the microphone from the grasping arm. Move the grasping arm to open the gripper.",
    "current_code": """
                class gpt_handover_mic(handover_mic):
                    def play_once(self):
                        pass
                """,
    "actor_list": {
        "self.microphone": {
            "name": "microphone",
            "description": "The microphone that needs to be handed over.",
            "modelname": "018_microphone",
        },
        "self.handover_middle_pose": {
            "name": "handover_middle_pose",
            "description": "The middle pose for the handover arm to grasp the microphone from the grasping arm.",
            "modelname": None,  # No specific model for this pose
        }
    }
}

HANGING_MUG = {
    "task_name": "hanging_mug",
    "task_description": "Use left arm to pick the mug on the table, rotate the mug and put the mug down in the middle of the table, use the right arm to pick the mug and hang it onto the rack.\
                        Move the grasping arm to the mug's position and grasp it. Move the grasping arm to a middle position before hanging.\
                        Grasp the mug with the hanging arm, and move the grasping arm back to its origin. Move the hanging arm to the target pose and hang the mug.\
                        Note: grasping arm is left arm, hanging arm is right arm.\
                              The target pose for hanging the mug is the functional point of the rack.",
    "current_code": """
                class gpt_hanging_mug(hanging_mug):
                    def play_once(self):
                        pass
                """,
    "actor_list": {
        "self.mug": {
            "name": "mug",
            "description": "The mug that needs to be hung onto the rack.",
            "modelname": "039_mug",
        },
        "self.rack": {
            "name": "rack",
            "description": "The rack where the mug should be hung.",
            "modelname": "040_rack",
        },
        "self.middle_pos": {
            "name": "middle_pos",
            "description": "The middle position where the grasping arm should be moved before hanging the mug.",
            "modelname": None,  # No specific model for this pose
        }
    }
}


MOVE_PILLBOTTLE_PAD = {
    "task_name": "move_pillbottle_pad",
    "task_description": "Use one arm to pick the pillbottle and place it onto the pad.\
                        Grasp the pillbottle. Get the target pose for placing the pillbottle, and place the pillbottle at the target pose.",
    "current_code": """
                class gpt_move_pillbottle_pad(move_pillbottle_pad):
                    def play_once(self):
                        pass
                """,
    "actor_list": {
        "self.pillbottle": {
            "name": "pillbottle",
            "description": "The pillbottle that needs to be moved to the pad.",
            "modelname": "080_pillbottle",
        },
        "self.pad": {
            "name": "pad",
            "description": "The pad where the pillbottle should be placed.",
            "modelname": "sapien-block1",
        },
    }
}

PLACE_A2B_LEFT = {
    "task_name": "place_a2b_left",
    "task_description": "Use appropriate arm to place object on the left of target object.\
                        Grasp the object with specified arm. And get target pose and adjust x position to place object to the left of target object.\
                        Place the object at the adjusted target object position.\
                        Note: You can decrease the x position of target pose by 0.13 to place object to the left of target object. (target_pose[0] -= 0.13)",
    "current_code": """
                class gpt_place_a2b_left(place_a2b_left):
                    def play_once(self):
                        pass
                """,
    "actor_list": {
        "self.object": {
            "name": "object",
            "description": "The object that needs to be placed on the left of the target object.",
            "modelname": None,  # Replace with actual model name
        },
        "self.target_object": {
            "name": "target_object",
            "description": "The target object where the object should be placed to its left, you can get the target pose from this object by target_pose = self.target_object.get_pose().p.tolist()",
            "modelname": None,  # Replace with actual model name
        },
    }
}

PLACE_A2B_RIGHT = {
    "task_name": "place_a2b_right",
    "task_description": "Use appropriate arm to place object on the right of target object.\
                        Grasp the object with specified arm. And get target pose and adjust x position to place object to the right of target object.\
                        Place the object at the adjusted target object position.\
                        Note: You can increase the x position of target pose by 0.13 to place object to the right of target object. (target_pose[0] += 0.13)",
    "current_code": """
                class gpt_place_a2b_right(place_a2b_right):
                    def play_once(self):
                        pass
                """,
    "actor_list": {
        "self.object": {
            "name": "object",
            "description": "The object that needs to be placed on the right of the target object.",
            "modelname": None,  # Replace with actual model name
        },
        "self.target_object": {
            "name": "target_object",
            "description": "The target object where the object should be placed to its left, you can get the target pose from this object by target_pose = self.target_object.get_pose().p.tolist()",
            "modelname": None,  # Replace with actual model name
        },
    }
}

PLACE_BREAD_BASKET = {
    "task_name": "place_bread_basket",
    "task_description": "If there is one bread on the table, use one arm to grab the bread and put it in the basket. If there are two breads on the table, use two arms to simultaneously grab up two breads and put them in the basket.\
                        Grasp the bread. If there is one bread, place the bread into the basket. If there is two breads, place left bread into the basket, and place right bread into the basket when move left arm back to origin.\
                        Note: You should move the arm back to origin after placing the bread to avoid collisions.",
    "current_code": """
                class gpt_place_bread_basket(place_bread_basket):
                    def play_once(self):
                        pass
                """,
    "actor_list": {
        "self.bread[id]": {
            "name": "bread[id]",
            "description": "A list of breads that need to be placed in the basket. If there is one bread, id=0. If there are two breads, id=0 and id=1.",
            "modelname": "075_bread",
        },
        "self.breadbasket": {
            "name": "breadbasket",
            "description": "The basket where the bread needs to be placed.",
            "modelname": "076_breadbasket",
        },
    }
}

# 很奇怪....
PLACE_BREAD_SKILLET = {
    "task_name": "place_bread_skillet",
    "task_description": "If there is one bread on the table, use one arm to grab the bread and put it into the skillet.\
                        Grasp the skillet and bread simultaneously with dual arms. Get the functional point of the skillet as placement target for the bread.\
                        Place the bread onto the skillet.",
    "current_code": """
                class gpt_place_bread_skillet(place_bread_skillet):
                    def play_once(self):
                        pass
                """,
    "actor_list": {
        "self.bread": {
            "name": "bread",
            "description": "The bread that needs to be placed in the skillet.",
            "modelname": "075_bread",
        },
        "self.skillet": {
            "name": "skillet",
            "description": "The skillet where the bread needs to be placed.",
            "modelname": "106_skillet",
        }
    }
}

# 感觉也是sb任务
PLACE_CAN_BASKET = {
    "task_name": "place_can_basket",
    "task_description": "Use one arm to pick up the can and place it into the basket. Use the other arm to lift up the basket.\
                        Grasp the can with the specified arm. Place the can at the selected position into the basket. Lift the basket with the opposite arm.\
                        Note: You should not open the gripper after lifting the basket.\
                              The height of lifting the basket is 5 cm.",
    "current_code": """
                class gpt_place_can_basket(place_can_basket):
                    def play_once(self):
                        pass
                """,
    "actor_list": {
        "self.can": {
            "name": "can",
            "description": "The can that needs to be placed in the basket.",
            "modelname": "071_can",
        },
        "self.basket": {
            "name": "basket",
            "description": "The basket where the can needs to be placed.",
            "modelname": "110_basket",
        },
        "self.get_arm_pose(arm_tag=self.arm_tag)": {
            "name": "place_pose",
            "description": "The target pose where the can should be placed in the basket.",
            "modelname": None,
        }
    }
}

# ======================== 2 ==================================
PLACE_CANS_PLASTICBOX = {
    "task_name": "place_cans_plasticbox",
    "task_description": "Use dual arm to pick and place cans into plasticbox.\
                        Grasp both objects with dual arms. Place left object into plastic box at target point 1,\
                        and then left arm moves back to origin while right arm places object into plastic box at target point 0.\
                        Grasp the second can with the right arm and place it into the plastic box at target point 0. Right arm moves back to original position.\
                        Note: You should use left arm to grasp object 1 and right arm to grasp object 2.\
                        Don't set pre_dis_axis to fp, because the pre_dis_axis is not used in this task.",
    "current_code": """
                class gpt_place_cans_plasticbox(place_cans_plasticbox):
                    def play_once(self):
                        pass
                """,
    "actor_list": {
        "self.object1": {
            "name": "object1",
            "description": "The first object to be placed in the plastic box.",
            "modelname": "071_can",
        },
        "self.object2": {
            "name": "object2",
            "description": "The second object to be placed in the plastic box.",
            "modelname": "071_can",
        },
        "self.plasticbox": {
            "name": "plasticbox",
            "description": "The plastic box where the objects need to be placed.",
            "modelname": "062_plasticbox",
        },
    }
}

PLACE_FAN = {
    "task_name": "place_fan",
    "task_description": "Grab the fan and place it on a colored pad.\
                        Grasp the fan with the selected arm. Place the fan to the target pose.\
                        Note: The height of lifting the fan is small. Fan have front and back, so you should use constraint 'align' to align the fan's front with the pad's front.",
    "current_code": """
                class gpt_place_fan(place_fan):
                    def play_once(self):
                        pass
                """,
    "actor_list": {
        "self.fan": {
            "name": "fan",
            "description": "The fan that needs to be placed on the pad.",
            "modelname": "099_fan",
        },
        "self.target_pose": {
            "name": "target_pose",
            "description": "The target pose where the fan should be placed on the pad.",
            "modelname": None,
        }
    }
}

PLACE_BURGER_FRIES = {
    "task_name": "place_burger_fries",
    "task_description": "Use dual arm to pick the hamburg and frenchfries and put them onto the tray.\
                        Dual grasp of hamburg and french fries. Get target poses from tray for placing. And place hamburg on tray, then place french fries on tray while moving the arm that placed hamburg back to origin.\
                        Note: Use left arm to grasp hamburg and right arm to grasp french fries.\
                              The target pose for placing hamburg and french fries is the functional point 0 and 1 of the tray respectively.",
    "current_code": """
                class gpt_place_burger_fries(place_burger_fries):
                    def play_once(self):
                        pass
                """,
    "actor_list": {
        "self.hamburg": {
            "name": "hamburg",
            "description": "The hamburg that needs to be placed on the tray.",
            "modelname": "006_hamburg",
        },
        "self.frenchfries": {
            "name": "frenchfries",
            "description": "The french fries that needs to be placed on the tray.",
            "modelname": "005_french-fries",
        },
        "self.tray": {
            "name": "tray",
            "description": "The tray where the hamburg and french fries need to be placed.",
            "modelname": "008_tray",
        },
    }
}

PLACE_MOUSE_PAD = {
    "task_name": "place_mouse_pad",
    "task_description": "Grasp the mouse and place it on a colored pad.\
                        Grasp the mouse with the selected arm. Place the mouse at the target location.\
                        Note: The mouse have front and back, so you should use constraint 'align' to align the mouse's front with the pad's front.",
    "current_code": """
                class gpt_place_mouse_pad(place_mouse_pad):
                    def play_once(self):
                        pass
                """,
    "actor_list": {
        "self.mouse": {
            "name": "mouse",
            "description": "The mouse that needs to be placed on the pad.",
            "modelname": "047_mouse",
        },
        "self.target_pose": {
            "name": "target_pose",
            "description": "The target pose where the mouse should be placed on the pad.",
            "modelname": None,
        }
    }
}

# sb任务
PLACE_OBJECT_BASKET = {
    "task_name": "place_object_basket",
    "task_description": "Use one arm to grab the target object and put it in the basket, then use the other arm to grab the basket, and finally move the basket slightly away.\
                        Grasp the object with the specified arm. Place the object at the selected position into the basket. Lift the basket with the opposite arm.\
                        Note: You should not open the gripper after lifting the basket.\
                              The height of lifting the basket is 5 cm.",
    "current_code": """
                class gpt_place_object_basket(place_object_basket):
                    def play_once(self):
                        pass
                """,
    "actor_list": {
        "self.object": {
            "name": "object",
            "description": "The object that needs to be placed in the basket.",
            "modelname": None,  # Replace with actual model name
        },
        "self.basket": {
            "name": "basket",
            "description": "The basket where the object needs to be placed.",
            "modelname": "110_basket",
        },
    }
}

PLACE_OBJECT_SCALE = {
    "task_name": "place_object_scale",
    "task_description": "Use one arm to grab the object and put it on the scale.\
                        Grasp the object with the selected arm. Place the object on the scale.\ ",
    "current_code": """
                class gpt_place_object_scale(place_object_scale):
                    def play_once(self):
                        PLACEHOLDER= None
                        #object to pick and place, you need change PLACEHOLDER to the actual object variable in the task
                        object= PLACEHOLDER
                        pre_grasp_dis=PLACEHOLDER
                        grasp_dis=PLACEHOLDER
                        contract_point_id_grasp=PLACEHOLDER  
                        move_by_displacement_z=PLACEHOLDER
                        target=PLACEHOLDER
                        target_func_point_id=PLACEHOLDER
                        functional_point_id=PLACEHOLDER
                        place_pre_dis=PLACEHOLDER
                        place_dis=PLACEHOLDER

                        # don't change any code below this line,only need to change PLACEHOLDER above
                        
                        object_pose = object.get_pose().p
                        target_pose = target.get_functional_point(functional_point_id)
                        # Select arm based on object's x position (right if positive, left if negative)
                        self.arm_tag = ArmTag("right" if object_pose[0] > 0 else "left")

                        # Grasp the object using selected arm with specific contact point
                        self.move(
                            self.grasp_actor(
                                object,
                                arm_tag=self.arm_tag,
                                contact_point_id=contract_point_id_grasp,
                                pre_grasp_dis=pre_grasp_dis,
                                grasp_dis=grasp_dis,
                            ))
                        # Lift the object up along z-axis
                        self.move(self.move_by_displacement(self.arm_tag, z=move_by_displacement_z, move_axis="world"))

                        # Place the object onto the functional point
                        self.move(
                            self.place_actor(
                                object,
                                target_pose=target_pose,
                                arm_tag=self.arm_tag,
                                pre_dis=place_pre_dis,
                                dis=place_dis,
                            ))
                        # Move the arm up by 0.1m after placing
                        self.move(self.move_by_displacement(self.arm_tag, z=0.1, move_axis="arm"))
                """,
    "actor_list": {
        "self.object": {
            "name": "object",
            "description": "The object that needs to be placed on the scale.",
            "modelname": None, # The object can be any object that is specified in the task  
        },
        "self.scale": {
            "name": "scale",
            "description": "The scale where the object needs to be placed.",
            "modelname": "072_electronicscale",
        },
    }
}

PLACE_OBJECT_STAND = {
    "task_name": "place_object_stand",
    "task_description": "Use appropriate arm to place the object on the stand.\
                        Grasp the object with the specified arm. Place the object onto the display stand.\
                        Note: Set functional_point_id = None and pre_dis_axis='fp', because the object can be any object that is specified in the task.",
    "current_code": """
                class gpt_place_object_stand(place_object_stand):
                    def play_once(self):
                        PLACEHOLDER= None
                        #object to pick and place, you need change PLACEHOLDER to the actual object variable in the task
                        object= PLACEHOLDER
                        pre_grasp_dis=PLACEHOLDER
                        grasp_dis=PLACEHOLDER
                        contract_point_id_grasp=PLACEHOLDER
                        move_by_displacement_z=PLACEHOLDER
                        target=PLACEHOLDER
                        target_func_point_id=PLACEHOLDER
                        functional_point_id=PLACEHOLDER
                        place_pre_dis=PLACEHOLDER
                        place_dis=PLACEHOLDER

                        # don't change any code below this line,only need to change PLACEHOLDER above
                        
                        object_pose = object.get_pose().p
                        target_pose = target.get_functional_point(target_func_point_id)
                        # Select arm based on object's x position (right if positive, left if negative)
                        self.arm_tag = ArmTag("right" if object_pose[0] > 0 else "left")

                        # Grasp the object using selected arm with specific contact point
                        self.move(
                            self.grasp_actor(
                                object,
                                arm_tag=self.arm_tag,
                                contact_point_id=contract_point_id_grasp,
                                pre_grasp_dis=pre_grasp_dis,
                                grasp_dis=grasp_dis,
                            ))
                        # Lift the object up along z-axis
                        self.move(self.move_by_displacement(self.arm_tag, z=move_by_displacement_z, move_axis="arm"))

                        # Place the object onto the functional point
                        self.move(
                            self.place_actor(
                                object,
                                target_pose=target_pose,
                                arm_tag=self.arm_tag,
                                pre_dis=place_pre_dis,
                                dis=place_dis,
                                functional_point_id=functional_point_id,
                            ))
                        # Move the arm up by 0.1m after placing
                        self.move(self.move_by_displacement(self.arm_tag, z=0.1, move_axis="arm"))
                """,
    "actor_list": {
        "self.object": {
            "name": "object",
            "description": "The object that needs to be placed on the stand.",
            "modelname": None,  # The object can be any object that is specified in the task
        },
        "self.displaystand": {
            "name": "displaystand",
            "description": "The display stand where the object needs to be placed.",
            "modelname": "074_displaystand",
        }
    }
}

PLACE_PHONE_STAND = {
    "task_name": "place_phone_stand",
    "task_description": "Pick up the phone and put it on the phone stand.\
                        Grasp the phone with specified arm. Place the phone onto the stand's functional point and align the points.",
    "current_code": PICK_AND_PLACE_CODE_EXAMPLE,
    "actor_list": {
        "self.phone": {
            "name": "phone",
            "description": "The phone that needs to be placed on the stand.",
            "modelname": "077_phone",
        },
        "self.stand": {
            "name": "stand",
            "description": "The phone stand where the phone needs to be placed.",
            "modelname": "078_phonestand",
        },
    }
}

# same problem as click_alarmclock and click_bell
PRESS_STAPLER = {
    "task_name": "press_stapler",
    "task_description": "Use one arm to press the stapler.\
                        Move arm to the position of the stapler and close the gripper. Move the stapler down slightly.\
                        Note: You can use self.grasp_actor() to simulate the action of move to the position of stapler or pressing the stapler.\
                        The stapler should be pressed at the top center.",
    "current_code": """
                class gpt_press_stapler(press_stapler):
                    def play_once(self):
                        pass
                """,
    "actor_list": {
        "self.stapler": {
            "name": "stapler",
            "description": "The stapler that needs to be pressed.",
            "modelname": "048_stapler",
        }
    }
}


ROTATE_QRCODE = {
    "task_name": "rotate_qrcode",
    "task_description": "Use arm to catch the qrcode board on the table, pick it up and rotate to let the qrcode face towards you.\
                        Grasp the QR code with specified pre-grasp distance. Place the QR code at the target position.\
                        Note: The QR code have front and back, so you should use constraint 'align' to align the QR code's front with the target position.\
                        Don't use functional point of the QR code when placing it.",
    "current_code": """
                class gpt_rotate_qrcode(rotate_qrcode):
                    def play_once(self):
                        pass
                """,
    "actor_list": {
        "self.qrcode": {
            "name": "qrcode",
            "description": "The QR code sign that needs to be rotated.",
            "modelname": "070_paymentsign",
        },
        "self.target_pose": {
            "name": "target_pose",
            "description": "The target pose where the QR code should be placed.",
            "modelname": None,  # No specific model for this pose
        }
    }
}

SCAN_OBJECT = {
    "task_name": "scan_object",
    "task_description": "Use one arm to pick the scanner and use the other arm to pick the object, and use the scanner to scan the object.\
                        Move the scanner and object to the gripper. Get object target pose and place the object. Move the scanner to align with the object.\
                        Note: The object target pose is dependent on the arm used to grasp the object.\
                              The scanner should be placed at a distance of 0.05 meters from the functional point of the object.\
                              You should not open the gripper after placing the object and scanner.",
    "current_code": """
                class gpt_scan_object(scan_object):
                    def play_once(self):
                        pass
                """,
    "actor_list": {
        "self.scanner": {
            "name": "scanner",
            "description": "The scanner that needs to be used.",
            "modelname": "024_scanner",
        },
        "self.object": {
            "name": "object",
            "description": "The object that needs to be scanned.",
            "modelname": "112_tea-box",  # The object can be any object that is specified in the task
        },
        "self.left_object_target_pose": {
            "name": "left_object_target_pose",
            "description": "The target pose for the object when grasped with the left arm.",
            "modelname": None,  # No specific model for this pose
        },
        "self.right_object_target_pose": {
            "name": "right_object_target_pose",
            "description": "The target pose for the object when grasped with the right arm.",
            "modelname": None,  # No specific model for this pose
        },
    }
}

# sb任务，暂时还没写

STACK_BOWLS_THREE = {
    "task_name": "stack_bowls_three",
    "task_description": "Stack the three bowls on top of each other.\
                        Move bowl 1 to the target pose, then move bowl 2 above bowl 1, and finally move bowl 3 above bowl 2.\
                        Note: The target pose of bowl 2 is at 5 cm above bowl 1, and the target pose of bowl 3 is at 5 cm above bowl 2.\
                              All target pose is np.ndarray([x, y, z]), so you should concatenate the quaternion later.",
    "current_code": """
                class gpt_stack_bowls_three(stack_bowls_three):
                    def play_once(self):
                        pass
                """,
    "actor_list": {
        "self.bowl1": {
            "name": "bowl1",
            "description": "The first bowl that should be placed at the bottom, you can get bowl1's position by using self.bowl1.get_pose().p.",
            "modelname": "002_bowl",
        },
        "self.bowl2": {
            "name": "bowl2",
            "description": "The second bowl that should be placed above the first bowl, you can get bowl1's position by using self.bowl1.get_pose().p, you can get the target pose of bowl 2 by adding 5 cm to the z-axis of bowl 1's target pose.",
            "modelname": "002_bowl",
        },
        "self.bowl3": {
            "name": "bowl3",
            "description": "The third bowl that should be placed above the second bowl, you can get bowl2's position by using self.bowl2.get_pose().p, you can get the target pose of bowl 3 by adding 5 cm to the z-axis of bowl 2's target pose.",
            "modelname": "002_bowl",
        },
        "self.bowl1_target_pose": {
            "name": "bowl1_target_pose",
            "description": "The target pose for the first bowl. It's a numpy.ndarray([x, y, z]) that should use .tolist() to be concatenated with the quaternion later.",
            "modelname": None,  # No specific model for this pose
        },
        "self.quat_of_target_pose": {
            "name": "quat_of_target_pose",
            "description": "The quaternion of the target pose for the bowls, To be concatenated with the target pose.",
            "modelname": None,  # No specific model for this pose
        },
    }
}

STACK_BOWLS_TWO = {
    "task_name": "stack_bowls_two",
    "task_description": "Stack the two bowls on top of each other.\
                        Move bowl 1 to the target pose, then move bowl 2 above bowl 1.\
                        Note: The target pose of bowl 2 is at 5 cm above bowl 1.\
                              All target pose is np.ndarray([x, y, z]), so you should concatenate the quaternion later.",
    "current_code": """
                class gpt_stack_bowls_two(stack_bowls_two):
                    def play_once(self):
                        pass
                """,
    "actor_list": {
        "self.bowl1": {
            "name": "bowl1",
            "description": "The first bowl that should be placed at the bottom, you can get bowl1's position by using self.bowl1.get_pose().p.",
            "modelname": "002_bowl",
        },
        "self.bowl2": {
            "name": "bowl2",
            "description": "The second bowl that should be placed above the first bowl, you can get bowl1's position by using self.bowl1.get_pose().p, you can get the target pose of bowl 2 by adding 5 cm to the z-axis of bowl 1's target pose.",
            "modelname": "002_bowl",
        },
        "self.bowl1_target_pose": {
            "name": "bowl1_target_pose",
            "description": "The target pose for the first bowl. It's a numpy.ndarray([x, y, z]) that should use .tolist() to be concatenated with the quaternion later.",
            "modelname": None,  # No specific model for this pose
        },
        "self.quat_of_target_pose": {
            "name": "quat_of_target_pose",
            "description": "The quaternion of the target pose for the bowls, To be concatenated with the target pose.",
            "modelname": None,  # No specific model for this pose
        },
    }
}

#Note: You would better grasp the seal from top down direction.

STAMP_SEAL = {
    "task_name": "stamp_seal",
    "task_description": "Use one arm to pick the stamp and place it on the target block.\
                        Grasp the seal with specified arm. Place the seal on the target block.\
                        Note: Don't set pre_dis_axis to fp, because the pre_dis_axis is not used in this task.",
    "current_code": """
                class gpt_stamp_seal(stamp_seal):
                    def play_once(self):
                        pass
                """,
    "actor_list": {
        "self.seal": {
            "name": "seal",
            "description": "The seal that needs to be placed on the target block.",
            "modelname": "100_seal",
        },
        "self.target_pose": {
            "name": "target_pose",
            "description": "The target pose where the seal should be placed on the target block.",
            "modelname": None,  # No specific model for this pose
        }
    }
}


SHAKE_BOTTLE_HORIZONTALLY = {}


SHAKE_BOTTLE = {}


PUT_BOTTLES_DUSTBIN = {}



def get_all_tasks():
    return {
        key: value
        for key, value in globals().items()
        if key.isupper() and isinstance(value, dict) and value  # value非空dict
    }


