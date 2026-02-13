import json

class JSON单键值构建节点:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "键": ("STRING", ),
                "值": ("STRING", ),
            }
        }

    CATEGORY = "dong_tools/json_utils_qcnr_kpbl"
    FUNCTION = "json构建"
    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("json",)

    def json构建(self, 键, 值):
        if isinstance(值, str):
            s = 值.strip()
            if s:
                try:
                    值 = json.loads(s)
                except Exception:
                    if s.lower() == "true":
                        值 = True
                    elif s.lower() == "false":
                        值 = False
                    else:
                        try:
                            值 = int(s)
                        except ValueError:
                            try:
                                值 = float(s)
                            except ValueError:
                                值 = s
        elif isinstance(值, tuple):
            值 = list(值)
        data = {键: 值}
        json_body = json.dumps(data, ensure_ascii=False)
        return (json_body,)


class JSON多键值构建节点:
    MAX_DYNAMIC_PORTS = 10  # 支持最多10个 key/value 对，可按需要改

    @classmethod
    def INPUT_TYPES(cls):
        # 动态生成 key/value 输入口，命名为 key1, value1, key2, value2 ...
        optional_ports = {}
        for i in range(1, cls.MAX_DYNAMIC_PORTS + 1):
            optional_ports[f"key{i}"] = ("STRING",)
            optional_ports[f"value{i}"] = ("STRING",)
        return {"optional": optional_ports}

    CATEGORY = "dong_tools/json_utils_qcnr_kpbl"
    FUNCTION = "json构建"
    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("json",)

    def _parse_value(self, 值):
        if isinstance(值, str):
            s = 值.strip()
            if s:
                try:
                    return json.loads(s)
                except Exception:
                    if s.lower() == "true":
                        return True
                    elif s.lower() == "false":
                        return False
                    else:
                        try:
                            return int(s)
                        except ValueError:
                            try:
                                return float(s)
                            except ValueError:
                                return s
            return ""
        elif isinstance(值, tuple):
            return list(值)
        return 值

    def json构建(self, **kwargs):
        """
        kwargs 中包含 key1, value1, key2, value2 ...
        会把非空的 key/value 组合成 JSON，自动类型转换
        空值或 None 会被跳过
        """
        data = {}
        # 按顺序处理 key/value 对
        for i in range(1, self.MAX_DYNAMIC_PORTS + 1):
            key = kwargs.get(f"key{i}")
            value = kwargs.get(f"value{i}")
            if key and value not in (None, ""):  # key 不空且 value 有实际内容才加入
                data[key] = self._parse_value(value)
        json_body = json.dumps(data, ensure_ascii=False, indent=2)
        return (json_body,)


class JSON合并节点:

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "json1": ("STRING", {"default": "{}"}),
                "json2": ("STRING", {"default": "{}"}),
            }
        }

    CATEGORY = "dong_tools/json_utils_qcnr_kpbl"
    FUNCTION = "JSON合并"
    RETURN_TYPES = ("BOOLEAN", "STRING")
    RETURN_NAMES = ("state", "json")

    def JSON合并(self, json1, json2):
        """
        将两个 JSON 字符串合并为一个 JSON 字符串
        如果存在相同 key，则返回 False 并提示
        """
        try:
            dict1 = json.loads(json1) if json1.strip() else {}
            dict2 = json.loads(json2) if json2.strip() else {}

            if not isinstance(dict1, dict) or not isinstance(dict2, dict):
                return (False, "输入必须是 JSON 对象")

            # 检查重复 key
            duplicate_keys = set(dict1.keys()) & set(dict2.keys())
            if duplicate_keys:
                return (False, f"检测到重复 key: {', '.join(duplicate_keys)}")

            # 合并 dict1 和 dict2
            merged = {**dict1, **dict2}
            return (True, json.dumps(merged, ensure_ascii=False,indent=2))
        except Exception as e:
            return (False, f"JSON 合并错误: {str(e)}")
