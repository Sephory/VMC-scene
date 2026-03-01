"""
VMC OSC receiver.

Listens for VMC protocol messages over UDP in a daemon background thread
and writes parsed bone/root data into the shared Skeleton model.

Default port: 39539 (VMC standard)
"""

import threading

from pythonosc.dispatcher import Dispatcher
from pythonosc.osc_server import ThreadingOSCUDPServer

from bone_names import normalize_bone_name
from skeleton import Skeleton


class VMCReceiver:
    DEFAULT_IP = "0.0.0.0"
    DEFAULT_PORT = 39539

    def __init__(
        self,
        skeleton: Skeleton,
        ip: str = DEFAULT_IP,
        port: int = DEFAULT_PORT,
    ) -> None:
        self._skeleton = skeleton

        dispatcher = Dispatcher()
        dispatcher.map("/VMC/Ext/Bone/Pos", self._handle_bone)
        dispatcher.map("/VMC/Ext/Root/Pos", self._handle_root)
        dispatcher.map("/VMC/Ext/Hmd/Pos", self._handle_hmd)
        dispatcher.map("/VMC/Ext/Con/Pos", self._handle_controller)

        self._server = ThreadingOSCUDPServer((ip, port), dispatcher)
        self._thread = threading.Thread(
            target=self._server.serve_forever,
            name="VMCReceiverThread",
            daemon=True,
        )

    def start(self) -> None:
        """Start listening for VMC messages in a background daemon thread."""
        self._thread.start()

    def stop(self) -> None:
        """Shut down the OSC server (blocks until the server stops)."""
        self._server.shutdown()

    # ------------------------------------------------------------------
    # OSC message handlers
    # ------------------------------------------------------------------

    def _handle_bone(self, address: str, *args) -> None:
        """Handle /VMC/Ext/Bone/Pos — individual bone transform."""
        if len(args) < 8:
            return
        name = normalize_bone_name(str(args[0]))
        px, py, pz = float(args[1]), float(args[2]), float(args[3])
        qx, qy, qz, qw = float(args[4]), float(args[5]), float(args[6]), float(args[7])
        self._skeleton.update_bone(name, (px, py, pz), (qx, qy, qz, qw))

    def _handle_root(self, address: str, *args) -> None:
        """Handle /VMC/Ext/Root/Pos — avatar root transform."""
        if len(args) < 8:
            return
        # args[0] is the name ("root"), we only care about transform values
        px, py, pz = float(args[1]), float(args[2]), float(args[3])
        qx, qy, qz, qw = float(args[4]), float(args[5]), float(args[6]), float(args[7])
        self._skeleton.update_root((px, py, pz), (qx, qy, qz, qw))

    def _handle_hmd(self, address: str, *args) -> None:
        """Handle /VMC/Ext/Hmd/Pos — head-mounted display transform."""
        if len(args) < 8:
            return
        # args[0] is the device serial number
        px, py, pz = float(args[1]), float(args[2]), float(args[3])
        qx, qy, qz, qw = float(args[4]), float(args[5]), float(args[6]), float(args[7])
        self._skeleton.update_bone("_HMD", (px, py, pz), (qx, qy, qz, qw))

    def _handle_controller(self, address: str, *args) -> None:
        """Handle /VMC/Ext/Con/Pos — controller transform."""
        if len(args) < 8:
            return
        serial = str(args[0])
        px, py, pz = float(args[1]), float(args[2]), float(args[3])
        qx, qy, qz, qw = float(args[4]), float(args[5]), float(args[6]), float(args[7])
        # Distinguish left vs right controller by serial suffix heuristic
        bone_name = "_CON_R" if serial.endswith("_1") else "_CON_L"
        self._skeleton.update_bone(bone_name, (px, py, pz), (qx, qy, qz, qw))
