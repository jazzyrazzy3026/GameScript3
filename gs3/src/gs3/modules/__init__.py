from .PhysicsService import PhysicsService
from .MeshService import MeshService
from .AnimationService import AnimationService
from .WebService import WebService
from .ShaderService import ShaderService
from .ColorService import ColorService
from .EnvironmentService import EnvironmentService
from .NoiseService import NoiseService
from .ModelService import ModelService
from .ParticleService import ParticleService
from .RenderService import RenderService
from .LightingService import LightingService
from .ShadowService import ShadowService
from .ServerService import ServerService
from .GraphicsService import GraphicsService
from .AudioService import AudioService
from .TerrainRenderService import TerrainRenderService
from .TextureService import TextureService
from .NetworkingService import NetworkingService
def create_service_registry():
    return {"PhysicsService": PhysicsService(), "MeshService": MeshService(), "AnimationService": AnimationService(), "WebService": WebService(), "ShaderService": ShaderService(), "ColorService": ColorService(), "EnvironmentService": EnvironmentService(), "NoiseService": NoiseService(), "ModelService": ModelService(), "ParticleService": ParticleService(), "RenderService": RenderService(), "LightingService": LightingService(), "ShadowService": ShadowService(), "ServerService": ServerService(), "GraphicsService": GraphicsService(), "AudioService": AudioService(), "TerrainRenderService": TerrainRenderService(), "TextureService": TextureService(), "NetworkingService": NetworkingService()}
__all__=['PhysicsService', 'MeshService', 'AnimationService', 'WebService', 'ShaderService', 'ColorService', 'EnvironmentService', 'NoiseService', 'ModelService', 'ParticleService', 'RenderService', 'LightingService', 'ShadowService', 'ServerService', 'GraphicsService', 'AudioService', 'TerrainRenderService', 'TextureService', 'NetworkingService' , "create_service_registry"]