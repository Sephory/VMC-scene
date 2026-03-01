"""
Ursina-based real-time skeleton visualizer.

Each bone joint is rendered as a small sphere (JointEntity).
Bone limbs connecting parent-child joints are rendered as thin scaled cubes
(LimbEntity) oriented along the limb direction.

Coordinate conversion (Unity left-handed Y-up → Ursina right-handed Y-up):
  position: negate Z  →  (px, py, -pz)
  quaternion: negate qz  →  (qx, qy, -qz, qw)
"""

from ursina import Entity, Vec3, color, destroy

from bone_names import BONE_CONNECTIONS
from skeleton import BoneData, Skeleton

# Bones rendered with a distinct colour/size
_ROOT_BONES = {"Hips"}
_DEVICE_BONES = {"_HMD", "_CON_L", "_CON_R"}


def _vmc_to_ursina_pos(px: float, py: float, pz: float) -> Vec3:
    return Vec3(px, py, -pz)


def _vmc_to_ursina_quat(qx: float, qy: float, qz: float, qw: float) -> tuple:
    return (qx, qy, -qz, qw)


class JointEntity(Entity):
    """A sphere representing a single bone joint."""

    def __init__(self, bone_name: str) -> None:
        if bone_name in _ROOT_BONES:
            joint_color = color.yellow
            joint_scale = 0.08
        elif bone_name in _DEVICE_BONES:
            joint_color = color.orange
            joint_scale = 0.07
        else:
            joint_color = color.cyan
            joint_scale = 0.04

        super().__init__(
            model="sphere",
            color=joint_color,
            scale=joint_scale,
        )
        self.bone_name = bone_name

    def sync(self, bone: BoneData) -> None:
        """Update position and rotation from bone data."""
        px, py, pz = bone.position
        self.position = _vmc_to_ursina_pos(px, py, pz)
        qx, qy, qz, qw = bone.quaternion
        self.quaternion = _vmc_to_ursina_quat(qx, qy, qz, qw)


class LimbEntity(Entity):
    """A thin scaled cube representing the segment between two joints."""

    def __init__(self) -> None:
        super().__init__(
            model="cube",
            color=color.white,
        )

    def sync(self, start: Vec3, end: Vec3) -> None:
        """Reposition and reorient the limb between start and end world positions."""
        direction = end - start
        length = direction.length()
        if length < 1e-6:
            self.enabled = False
            return

        self.enabled = True
        self.position = (start + end) * 0.5
        self.scale = Vec3(0.02, length, 0.02)
        self.look_at(end, axis="y")


class SkeletonVisualizer(Entity):
    """
    Ursina Entity whose update() is called every frame.

    Reads the latest bone data from the shared Skeleton model and synchronises
    JointEntity and LimbEntity instances to match.
    """

    def __init__(self, skeleton: Skeleton) -> None:
        super().__init__()
        self._skeleton = skeleton
        self._joints: dict[str, JointEntity] = {}
        self._limbs: dict[tuple[str, str], LimbEntity] = {}

    # ------------------------------------------------------------------
    # Per-frame update (called automatically by Ursina)
    # ------------------------------------------------------------------

    def update(self) -> None:
        bones = self._skeleton.get_bones()

        # Update joint spheres
        for name, bone_data in bones.items():
            if name not in self._joints:
                self._joints[name] = JointEntity(name)
            self._joints[name].sync(bone_data)

    # Destroy joints for bones that are no longer being received
    # (optional — leave in place to avoid flicker during brief gaps)

        # Update limb segments
        for parent_name, child_name in BONE_CONNECTIONS:
            if parent_name not in bones or child_name not in bones:
                # Hide limb if either endpoint is missing
                key = (parent_name, child_name)
                if key in self._limbs:
                    self._limbs[key].enabled = False
                continue

            key = (parent_name, child_name)
            if key not in self._limbs:
                self._limbs[key] = LimbEntity()

            parent_pos_raw = bones[parent_name].position
            child_pos_raw = bones[child_name].position
            start = _vmc_to_ursina_pos(*parent_pos_raw)
            end = _vmc_to_ursina_pos(*child_pos_raw)
            self._limbs[key].sync(start, end)

    def cleanup(self) -> None:
        """Destroy all managed entities."""
        for joint in self._joints.values():
            destroy(joint)
        for limb in self._limbs.values():
            destroy(limb)
        self._joints.clear()
        self._limbs.clear()
