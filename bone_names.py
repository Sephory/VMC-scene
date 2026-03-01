"""
VMC (VirtualMotionCapture) bone name constants and hierarchy.

VMC uses Unity's HumanBodyBones enum for bone names. Some senders prefix
names with an armature name (e.g., "Armature|Hips"), which is normalized
by strip_prefix().
"""

BONE_NAMES = [
    # Spine chain
    "Hips",
    "Spine",
    "Chest",
    "UpperChest",
    "Neck",
    "Head",
    # Eyes
    "LeftEye",
    "RightEye",
    # Left arm
    "LeftShoulder",
    "LeftUpperArm",
    "LeftLowerArm",
    "LeftHand",
    # Right arm
    "RightShoulder",
    "RightUpperArm",
    "RightLowerArm",
    "RightHand",
    # Left leg
    "LeftUpperLeg",
    "LeftLowerLeg",
    "LeftFoot",
    "LeftToes",
    # Right leg
    "RightUpperLeg",
    "RightLowerLeg",
    "RightFoot",
    "RightToes",
    # Left fingers
    "LeftThumbProximal",
    "LeftThumbIntermediate",
    "LeftThumbDistal",
    "LeftIndexProximal",
    "LeftIndexIntermediate",
    "LeftIndexDistal",
    "LeftMiddleProximal",
    "LeftMiddleIntermediate",
    "LeftMiddleDistal",
    "LeftRingProximal",
    "LeftRingIntermediate",
    "LeftRingDistal",
    "LeftLittleProximal",
    "LeftLittleIntermediate",
    "LeftLittleDistal",
    # Right fingers
    "RightThumbProximal",
    "RightThumbIntermediate",
    "RightThumbDistal",
    "RightIndexProximal",
    "RightIndexIntermediate",
    "RightIndexDistal",
    "RightMiddleProximal",
    "RightMiddleIntermediate",
    "RightMiddleDistal",
    "RightRingProximal",
    "RightRingIntermediate",
    "RightRingDistal",
    "RightLittleProximal",
    "RightLittleIntermediate",
    "RightLittleDistal",
]

# Maps each bone to its parent bone name (None for root)
BONE_PARENT: dict[str, str | None] = {
    "Hips": None,
    "Spine": "Hips",
    "Chest": "Spine",
    "UpperChest": "Chest",
    "Neck": "UpperChest",
    "Head": "Neck",
    "LeftEye": "Head",
    "RightEye": "Head",
    "LeftShoulder": "UpperChest",
    "LeftUpperArm": "LeftShoulder",
    "LeftLowerArm": "LeftUpperArm",
    "LeftHand": "LeftLowerArm",
    "RightShoulder": "UpperChest",
    "RightUpperArm": "RightShoulder",
    "RightLowerArm": "RightUpperArm",
    "RightHand": "RightLowerArm",
    "LeftUpperLeg": "Hips",
    "LeftLowerLeg": "LeftUpperLeg",
    "LeftFoot": "LeftLowerLeg",
    "LeftToes": "LeftFoot",
    "RightUpperLeg": "Hips",
    "RightLowerLeg": "RightUpperLeg",
    "RightFoot": "RightLowerLeg",
    "RightToes": "RightFoot",
    # Left fingers
    "LeftThumbProximal": "LeftHand",
    "LeftThumbIntermediate": "LeftThumbProximal",
    "LeftThumbDistal": "LeftThumbIntermediate",
    "LeftIndexProximal": "LeftHand",
    "LeftIndexIntermediate": "LeftIndexProximal",
    "LeftIndexDistal": "LeftIndexIntermediate",
    "LeftMiddleProximal": "LeftHand",
    "LeftMiddleIntermediate": "LeftMiddleProximal",
    "LeftMiddleDistal": "LeftMiddleIntermediate",
    "LeftRingProximal": "LeftHand",
    "LeftRingIntermediate": "LeftRingProximal",
    "LeftRingDistal": "LeftRingIntermediate",
    "LeftLittleProximal": "LeftHand",
    "LeftLittleIntermediate": "LeftLittleProximal",
    "LeftLittleDistal": "LeftLittleIntermediate",
    # Right fingers
    "RightThumbProximal": "RightHand",
    "RightThumbIntermediate": "RightThumbProximal",
    "RightThumbDistal": "RightThumbIntermediate",
    "RightIndexProximal": "RightHand",
    "RightIndexIntermediate": "RightIndexProximal",
    "RightIndexDistal": "RightIndexIntermediate",
    "RightMiddleProximal": "RightHand",
    "RightMiddleIntermediate": "RightMiddleProximal",
    "RightMiddleDistal": "RightMiddleIntermediate",
    "RightRingProximal": "RightHand",
    "RightRingIntermediate": "RightRingProximal",
    "RightRingDistal": "RightRingIntermediate",
    "RightLittleProximal": "RightHand",
    "RightLittleIntermediate": "RightLittleProximal",
    "RightLittleDistal": "RightLittleIntermediate",
}

# (parent, child) pairs used to draw limb segments between joints
BONE_CONNECTIONS: list[tuple[str, str]] = [
    # Spine
    ("Hips", "Spine"),
    ("Spine", "Chest"),
    ("Chest", "UpperChest"),
    ("UpperChest", "Neck"),
    ("Neck", "Head"),
    # Left arm
    ("UpperChest", "LeftShoulder"),
    ("LeftShoulder", "LeftUpperArm"),
    ("LeftUpperArm", "LeftLowerArm"),
    ("LeftLowerArm", "LeftHand"),
    # Right arm
    ("UpperChest", "RightShoulder"),
    ("RightShoulder", "RightUpperArm"),
    ("RightUpperArm", "RightLowerArm"),
    ("RightLowerArm", "RightHand"),
    # Left leg
    ("Hips", "LeftUpperLeg"),
    ("LeftUpperLeg", "LeftLowerLeg"),
    ("LeftLowerLeg", "LeftFoot"),
    ("LeftFoot", "LeftToes"),
    # Right leg
    ("Hips", "RightUpperLeg"),
    ("RightUpperLeg", "RightLowerLeg"),
    ("RightLowerLeg", "RightFoot"),
    ("RightFoot", "RightToes"),
    # Left fingers (proximal only to keep it readable)
    ("LeftHand", "LeftThumbProximal"),
    ("LeftHand", "LeftIndexProximal"),
    ("LeftHand", "LeftMiddleProximal"),
    ("LeftHand", "LeftRingProximal"),
    ("LeftHand", "LeftLittleProximal"),
    ("LeftThumbProximal", "LeftThumbIntermediate"),
    ("LeftThumbIntermediate", "LeftThumbDistal"),
    ("LeftIndexProximal", "LeftIndexIntermediate"),
    ("LeftIndexIntermediate", "LeftIndexDistal"),
    ("LeftMiddleProximal", "LeftMiddleIntermediate"),
    ("LeftMiddleIntermediate", "LeftMiddleDistal"),
    ("LeftRingProximal", "LeftRingIntermediate"),
    ("LeftRingIntermediate", "LeftRingDistal"),
    ("LeftLittleProximal", "LeftLittleIntermediate"),
    ("LeftLittleIntermediate", "LeftLittleDistal"),
    # Right fingers
    ("RightHand", "RightThumbProximal"),
    ("RightHand", "RightIndexProximal"),
    ("RightHand", "RightMiddleProximal"),
    ("RightHand", "RightRingProximal"),
    ("RightHand", "RightLittleProximal"),
    ("RightThumbProximal", "RightThumbIntermediate"),
    ("RightThumbIntermediate", "RightThumbDistal"),
    ("RightIndexProximal", "RightIndexIntermediate"),
    ("RightIndexIntermediate", "RightIndexDistal"),
    ("RightMiddleProximal", "RightMiddleIntermediate"),
    ("RightMiddleIntermediate", "RightMiddleDistal"),
    ("RightRingProximal", "RightRingIntermediate"),
    ("RightRingIntermediate", "RightRingDistal"),
    ("RightLittleProximal", "RightLittleIntermediate"),
    ("RightLittleIntermediate", "RightLittleDistal"),
]


def normalize_bone_name(name: str) -> str:
    """Strip armature prefix from VMC bone names.

    Some VMC senders include the armature object name as a prefix, e.g.
    "Armature|Hips". This function returns only the bone name portion.
    """
    return name.split("|")[-1] if "|" in name else name
