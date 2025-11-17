from typing import Dict, Optional, Any


class Materials:
    """Класс материалов курса (композиция)"""

    def __init__(self):
        self._materials: Dict[str, str] = {}  # название -> содержимое

    def add_material(self, name: str, content: str):
        self._materials[name] = content

    def get_material(self, name: str) -> Optional[str]:
        return self._materials.get(name)

    def get_all_materials(self) -> Dict[str, str]:
        return self._materials.copy()

    def to_dict(self) -> Dict[str, Any]:
        return self._materials.copy()