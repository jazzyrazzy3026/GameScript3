from direct.showbase.ShowBase import ShowBase
from panda3d.core import AmbientLight, DirectionalLight, Vec4, Vec3

class GS3App(ShowBase):
    def __init__(self, scene):
        super().__init__()
        self.setBackgroundColor(0.08, 0.10, 0.15, 1)
        self.disableMouse()

        ambient = AmbientLight("gs3-ambient")
        ambient.setColor(Vec4(0.55, 0.55, 0.62, 1))
        ambient_node = self.render.attachNewNode(ambient)
        self.render.setLight(ambient_node)

        sun = DirectionalLight("gs3-sun")
        sun.setColor(Vec4(0.9, 0.88, 0.78, 1))
        sun_node = self.render.attachNewNode(sun)
        sun_node.setHpr(-35, -55, 0)
        self.render.setLight(sun_node)

        nodes = {}
        for item in scene.objects:
            if item.model:
                node = self.loader.loadModel(item.model)
                if node.isEmpty():
                    raise RuntimeError(f"Could not load model for '{item.name}': {item.model}")
            else:
                node = self.loader.loadModel("models/box")
            node.reparentTo(self.render)
            node.setName(item.name)
            node.setPos(*item.position)
            node.setHpr(*item.rotation)
            node.setScale(*item.scale)
            nodes[item.name] = node

        if scene.cameras:
            cam = scene.cameras[0]
            self.camera.setPos(*cam.position)
            target = nodes.get(cam.look_at) if cam.look_at else None
            if target:
                self.camera.lookAt(target)
            else:
                self.camera.lookAt(0, 0, 0)
            self.camLens.setFov(cam.fov)
        else:
            self.camera.setPos(0, -12, 5)
            self.camera.lookAt(0, 0, 0)

        # A simple ground plane makes the first scene easier to read.
        ground = self.loader.loadModel("models/plane")
        ground.reparentTo(self.render)
        ground.setScale(20)
        ground.setPos(0, 0, -1)
        ground.setColor(0.22, 0.34, 0.25, 1)

        self.setFrameRateMeter(True)
