"""
Thread-safe data model for VMC bone state.

The OSC receiver (vmc_receiver.py) writes bone data from background threads.
The Ursina visualizer (visualizer.py) reads bone data from the main thread.
A threading.Lock ensures consistent state across these boundaries.
"""

import threading
from dataclasses import dataclass, field


@dataclass
class BoneData:
    name: str
    position: tuple[float, float, float] = field(default_factory=lambda: (0.0, 0.0, 0.0))
    quaternion: tuple[float, float, float, float] = field(default_factory=lambda: (0.0, 0.0, 0.0, 1.0))


class Skeleton:
    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._bones: dict[str, BoneData] = {}
        self._root = BoneData(name="root")

    def update_bone(
        self,
        name: str,
        position: tuple[float, float, float],
        quaternion: tuple[float, float, float, float],
    ) -> None:
        with self._lock:
            self._bones[name] = BoneData(name=name, position=position, quaternion=quaternion)

    def update_root(
        self,
        position: tuple[float, float, float],
        quaternion: tuple[float, float, float, float],
    ) -> None:
        with self._lock:
            self._root = BoneData(name="root", position=position, quaternion=quaternion)

    def get_bones(self) -> dict[str, BoneData]:
        """Return a snapshot copy of all bone data."""
        with self._lock:
            return dict(self._bones)

    def get_root(self) -> BoneData:
        """Return a snapshot copy of the root transform."""
        with self._lock:
            return BoneData(
                name=self._root.name,
                position=self._root.position,
                quaternion=self._root.quaternion,
            )
