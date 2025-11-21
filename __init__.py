from .node import *

NODE_CLASS_MAPPINGS = {
                        "BLUEAI_OpenAI_Node": BLUEAI_OpenAI_Node,
                    }
NODE_DISPLAY_NAME_MAPPINGS = {
    "BLUEAI_OpenAI_Node": "BLUEAI OpenAI Node",
}

__all__ = ['NODE_CLASS_MAPPINGS', 'NODE_DISPLAY_NAME_MAPPINGS']