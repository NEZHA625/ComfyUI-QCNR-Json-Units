# ComfyUI-QCNR-Json-Units

ComfyUI custom nodes for handling JSON data. Provides tools for extracting values, building JSON objects, and merging JSON data.

## Features

- **JSON取值 (JSON Value Extraction)**: Extract values from JSON files or strings. Supports recursive key search.
- **JSON构建 (JSON Build)**: Create JSON objects with single or multiple key-value pairs.
- **JSON合并 (JSON Merge)**: Merge two JSON objects into one, with duplicate key detection.

## Nodes Description

### 1. JSON取值节点 (JSON Value Extraction)
- **Category**: `dong_tools/json_utils_qcnr_kpbl`
- **Input**:
  - `JSON路径或文本`: Path to a JSON file or a raw JSON string.
  - `键`: The key to search for.
  - `节点开关`: Enable or disable the node.
- **Output**:
  - `状态`: Boolean indicating success.
  - `值`: The extracted value formatted as a string.
- **Functionality**: Recursively searches for the specified key in the provided JSON data.

### 2. JSON单键值构建节点 (JSON Single Key Build)
- **Category**: `dong_tools/json_utils_qcnr_kpbl`
- **Input**:
  - `键`: Key name.
  - `值`: Value associated with the key. Supports auto-parsing of strings to JSON types (bool, int, float).
- **Output**:
  - `json`: The constructed JSON string.

### 3. JSON多键值构建节点 (JSON Multi Key Build)
- **Category**: `dong_tools/json_utils_qcnr_kpbl`
- **Input**:
  - `key1`...`key10`: Key names.
  - `value1`...`value10`: Corresponding values.
- **Output**:
  - `json`: The constructed JSON string.
- **Functionality**: Combines multiple key-value pairs into a single JSON object.

### 4. JSON合并节点 (JSON Merge)
- **Category**: `dong_tools/json_utils_qcnr_kpbl`
- **Input**:
  - `json1`: First JSON string.
  - `json2`: Second JSON string.
- **Output**:
  - `state`: Boolean indicating success.
  - `json`: The merged JSON string.
- **Functionality**: Merges two JSON objects. Returns an error if duplicate keys are found.

## Installation

1. Clone or download this repository into your `ComfyUI/custom_nodes/` directory.
   ```bash
   cd ComfyUI/custom_nodes/
   git clone https://github.com/NEZHA625/ComfyUI-QCNR-Json-Units.git
   ```
2. Restart ComfyUI.
