import os
from pathlib import Path


def list_files_recursive(directory):
    """
    Рекурсивно обходит директорию и возвращает список файлов с размерами и правами доступа.
    
    Args:
        directory: Путь к директории для обхода
        
    Returns:
        Список словарей с информацией о файлах
    """
    files_info = []
    
    for item in Path(directory).iterdir():
        if item.is_file():
            stat = item.stat()
            files_info.append({
                'path': str(item),
                'size': stat.st_size,
                'permissions': oct(stat.st_mode)[-3:]
            })
        elif item.is_dir():
            files_info.extend(list_files_recursive(item))
    
    return files_info


if __name__ == '__main__':
    # Использование переменной окружения для указания директории
    target_dir = os.getenv('TARGET_DIR', '.')
    
    result = list_files_recursive(target_dir)
    
    for file_info in result:
        print(f"Файл: {file_info['path']}")
        print(f"  Размер: {file_info['size']} байт")
        print(f"  Права доступа: {file_info['permissions']}")
        print()
