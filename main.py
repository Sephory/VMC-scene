"""
VMC Skeleton Viewer — entry point.

Receives VirtualMotionCapture (VMC) protocol data via OSC over UDP and
renders an animated 3D skeleton in real-time using Ursina.

Usage:
    python main.py [port]

Arguments:
    port  UDP port to listen on (default: 39539, the VMC standard port)

Controls (EditorCamera):
    Right-click drag  Orbit the camera around the skeleton
    Scroll wheel      Zoom in / out
    Middle-mouse drag Pan
    Alt+F             Reset camera to origin
"""

import sys

from ursina import Ursina, Entity, EditorCamera, color, Vec3, camera

from skeleton import Skeleton
from vmc_receiver import VMCReceiver
from visualizer import SkeletonVisualizer


VMC_LISTEN_IP = "0.0.0.0"
VMC_LISTEN_PORT = 39539


def setup_scene() -> None:
    """Add ground plane and world-axis markers to the scene."""
    # Ground plane for visual reference
    Entity(
        model="plane",
        scale=(4, 1, 4),
        color=color.dark_gray,
        y=0,
    )

    # World-axis markers (X=red, Y=green, Z=blue)
    Entity(model="cube", color=color.red,   scale=(1, 0.01, 0.01), position=(0.5, 0.01, 0))
    Entity(model="cube", color=color.green, scale=(0.01, 1, 0.01), position=(0, 0.5,  0))
    Entity(model="cube", color=color.blue,  scale=(0.01, 0.01, 1), position=(0, 0.01, 0.5))


def setup_camera() -> EditorCamera:
    """Create an orbit camera centred at hip height."""
    cam = EditorCamera(rotation_speed=150, zoom_speed=1.2)
    # Orbit pivot at roughly hip height (avatar stands ~1.7 units tall)
    cam.y = 0.9
    camera.z = -3.5
    return cam


def main() -> None:
    port = int(sys.argv[1]) if len(sys.argv) > 1 else VMC_LISTEN_PORT

    # 1. Shared data model (thread-safe)
    skeleton = Skeleton()

    # 2. Start OSC receiver in a daemon background thread before Ursina blocks
    receiver = VMCReceiver(skeleton, ip=VMC_LISTEN_IP, port=port)
    receiver.start()

    # 3. Initialise Ursina (must happen before creating Entity subclasses)
    app = Ursina(
        title="VMC Skeleton Viewer",
        borderless=False,
        fullscreen=False,
        development_mode=False,
    )

    # 4. Build scene — all Entity creation must happen after Ursina()
    setup_scene()
    setup_camera()
    SkeletonVisualizer(skeleton)

    print(f"VMC Skeleton Viewer — listening on {VMC_LISTEN_IP}:{port}")
    print("Camera: right-click drag = orbit | scroll = zoom | MMB = pan")

    # 5. Run the Ursina event loop (blocks until the window is closed)
    app.run()

    # Cleanup after window closes
    receiver.stop()


if __name__ == "__main__":
    main()
