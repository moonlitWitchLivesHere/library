import json
import os

class Storage:
    def save(self, items, path):
        if not isinstance(items, list):
            raise ValueError('Save принимает только список')

        with open(path, 'w', encoding='utf-8') as json_file:
            json.dump([item.to_dict() for item in items], json_file, ensure_ascii=False, indent=2)

    def load(self, path, model_class):
        if not os.path.isfile(path):
            return []

        if os.path.getsize(path) == 0:
            return []

        try:
            with open(path,'r', encoding='utf-8') as json_file:
                result_info = json.load(json_file)
        except (json.JSONDecodeError, OSError) as e:
            raise RuntimeError(f"Не удалось загрузить {path}: {e}")

        return [model_class.from_dict(item) for item in result_info]

    def clear(self, path):
        with open(path, 'w', encoding='utf-8') as file:
            file.write('[]')

