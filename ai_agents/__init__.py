import os
import yaml
from yaml import CLoader as Loader


project_root = os.path.dirname(os.path.abspath(__file__))

model_config_path = "configs/model_config.yml"

with open(model_config_path, "r") as f:
    MODEL_CONFIG = yaml.load(f, Loader=Loader)