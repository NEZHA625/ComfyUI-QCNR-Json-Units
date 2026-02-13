import os
import sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from .JSON取值节点 import JSON取值节点
from .JSON构建节点 import JSON单键值构建节点
from .JSON构建节点 import JSON多键值构建节点
from .JSON构建节点 import JSON合并节点

NODE_CLASS_MAPPINGS = {
    "JSON取值节点":JSON取值节点,
    "JSON单键值构建节点":JSON单键值构建节点,
    "JSON多键值构建节点":JSON多键值构建节点,
    "JSON合并节点":JSON合并节点,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "JSON取值节点":"JSON取值",
    "JSON单键值构建节点":"JSON_Build",
    "JSON多键值构建节点":"JSON_Build_Multi",
    "JSON合并节点":"JSON合并",
}
