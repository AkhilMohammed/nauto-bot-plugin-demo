from nautobot.apps import NautobotAppConfig

class DemoPluginConfig(NautobotAppConfig):
    name = "nautobot_demo_plugin"
    verbose_name = "Demo Plugin"
    version = "0.1"
    author = "Akhil"
    author_email = "akhil@example.com"
    description = "Demo Nautobot plugin for POC"
    required_settings = []
    default_settings = {}

config = DemoPluginConfig
