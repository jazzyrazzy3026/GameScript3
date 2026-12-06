
from direct.showbase.ShowBase import ShowBase
from direct.showbase.ShowBaseGlobal import globalClock
from direct.task import Task
from panda3d.core import AmbientLight, DirectionalLight, Vec4


class GS3App(ShowBase):
    def __init__(self, scene):
        super().__init__()

        self.scene_data = scene
        self.nodes = {}
        self.started = set()

        # Window setup
        self.setBackgroundColor(0.08, 0.10, 0.15, 1)
        self.disableMouse()

        # Ambient lighting
        ambient = AmbientLight("gs3-ambient")
        ambient.setColor(Vec4(0.55, 0.55, 0.62, 1))

        ambient_node = self.render.attachNewNode(ambient)
        self.render.setLight(ambient_node)

        # Directional lighting
        sun = DirectionalLight("gs3-sun")
        sun.setColor(Vec4(0.9, 0.88, 0.78, 1))

        sun_node = self.render.attachNewNode(sun)
        sun_node.setHpr(-35, -55, 0)
        self.render.setLight(sun_node)

        # Create scene objects
        for obj in scene.objects:
            if obj.model:
                node = self.loader.loadModel(obj.model)
            else:
                node = self.loader.loadModel("models/box")

            if node.isEmpty():
                raise RuntimeError(
                    f"Could not load model for '{obj.name}': {obj.model}"
                )

            node.reparentTo(self.render)
            node.setName(obj.name)

            node.setPos(*obj.position)
            node.setHpr(*obj.rotation)
            node.setScale(*obj.scale)

            node.setPythonTag("gs3_components", list(obj.components))
            node.setPythonTag("gs3_scripts", list(obj.scripts))

            self.nodes[obj.name] = node

        # Camera setup
        if scene.cameras:
            cam = scene.cameras[0]

            self.camera.setPos(*cam.position)

            target = (
                self.nodes.get(cam.look_at)
                if cam.look_at
                else None
            )

            if target:
                self.camera.lookAt(target)
            else:
                self.camera.lookAt(0, 0, 0)

            self.camLens.setFov(cam.fov)

        else:
            self.camera.setPos(0, -12, 5)
            self.camera.lookAt(0, 0, 0)

        # Ground platform
        # Uses Panda3D's built-in box instead of missing models/plane.
        ground = self.loader.loadModel("models/box")

        if ground.isEmpty():
            raise RuntimeError("Could not load ground model: models/box")

        ground.reparentTo(self.render)
        ground.setName("GS3_Ground")

        ground.setScale(20, 20, 0.1)
        ground.setPos(0, 0, -1)
        ground.setColor(0.22, 0.34, 0.25, 1)

        # Debug information
        self.setFrameRateMeter(True)

        # Start GS3 update loop
        self.taskMgr.add(self._update, "gs3-update")

    # Execute script actions
    def _actions(self, object_name, script, actions, dt):
        node = self.nodes[object_name]

        for action in actions:
            a = action.args

            if action.name == "log":
                if len(a) != 1 or not isinstance(a[0], str):
                    raise RuntimeError(
                        "log expects one quoted string"
                    )

                print(f"[GS3:{object_name}/{script.name}] {a[0]}")

            elif action.name in (
                "rotate",
                "move",
                "set_position",
                "set_scale"
            ):

                if len(a) != 3 or any(
                    not isinstance(v, (int, float)) for v in a
                ):
                    raise RuntimeError(
                        f"{action.name} expects three numeric arguments"
                    )

                if action.name == "rotate":
                    h, p, r = node.getHpr()

                    node.setHpr(
                        h + a[0] * dt,
                        p + a[1] * dt,
                        r + a[2] * dt
                    )

                elif action.name == "move":
                    node.setPos(
                        node.getX() + a[0] * dt,
                        node.getY() + a[1] * dt,
                        node.getZ() + a[2] * dt
                    )

                elif action.name == "set_position":
                    node.setPos(*a)

                elif action.name == "set_scale":
                    node.setScale(*a)

            else:
                raise RuntimeError(
                    f"Unknown GS3 action '{action.name}'"
                )

    # Main update loop
    def _update(self, task):
        dt = min(globalClock.getDt(), 0.1)

        for obj in self.scene_data.objects:
            for name in obj.scripts:

                script = self.scene_data.scripts[name]
                key = (obj.name, name)

                # Run start actions once
                if key not in self.started:
                    self._actions(
                        obj.name,
                        script,
                        script.start_actions,
                        dt
                    )

                    self.started.add(key)

                # Run update actions every frame
                self._actions(
                    obj.name,
                    script,
                    script.update_actions,
                    dt
                )

        return Task.cont
