import json
import re
from pathlib import Path


PACKAGE_PATTERN = re.compile(r"[A-Z]+")


def validate_package_name(package):
    """Проверяет корректность названия пакета."""
    if not isinstance(package, str):
        raise ValueError("Название пакета должно быть строкой.")

    if not PACKAGE_PATTERN.fullmatch(package):
        raise ValueError(
            f"Недопустимое название пакета: {package}"
        )


def validate_dependency(dependency, graph):
    """Проверяет корректность зависимости."""
    if (
        not isinstance(dependency, str)
        or not PACKAGE_PATTERN.fullmatch(dependency)
    ):
        raise ValueError(
            f"Недопустимая зависимость: {dependency}"
        )

    if dependency not in graph:
        raise ValueError(
            f"Пакет {dependency} отсутствует в описании графа."
        )


def validate_package_dependencies(package, dependencies, graph):
    """Проверяет список зависимостей пакета."""
    if not isinstance(dependencies, list):
        raise ValueError(
            f"Зависимости пакета {package} должны быть списком."
        )

    for dependency in dependencies:
        validate_dependency(dependency, graph)


def validate_test_graph(graph):
    """Проверяет структуру и содержимое тестового графа."""
    if not isinstance(graph, dict) or not graph:
        raise ValueError("Граф должен быть непустым JSON-объектом.")

    for package, dependencies in graph.items():
        validate_package_name(package)
        validate_package_dependencies(
            package,
            dependencies,
            graph,
        )

    return graph


def load_test_repository(file_path):
    """Загружает и проверяет тестовый граф из JSON-файла."""
    try:
        with Path(file_path).open(
            "r",
            encoding="utf-8",
        ) as file:
            graph = json.load(file)
    except json.JSONDecodeError as error:
        raise ValueError(
            "Файл тестового репозитория содержит некорректный JSON."
        ) from error
    except OSError as error:
        raise ValueError(
            f"Не удалось прочитать файл: {file_path}"
        ) from error

    return validate_test_graph(graph)