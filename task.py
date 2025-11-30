import os
import shutil
import sys


def copy_files_recursive(src_dir: str, dst_dir: str) -> None:
    os.makedirs(dst_dir, exist_ok=True)

    try:
        entries = os.listdir(src_dir)
    except OSError as e:
        print(f"Помилка доступу до директорії {src_dir}: {e}")
        return

    for name in entries:
        src_path = os.path.join(src_dir, name)

        if os.path.isdir(src_path):
            copy_files_recursive(src_path, dst_dir)
        else:
            _, ext = os.path.splitext(name)
            if ext:
                ext = ext.lstrip(".").lower()
            else:
                ext = "no_ext"

            target_subdir = os.path.join(dst_dir, ext)
            os.makedirs(target_subdir, exist_ok=True)

            dst_path = os.path.join(target_subdir, name)

            try:
                shutil.copy2(src_path, dst_path)
            except OSError as e:
                print(f"Не вдалося скопіювати {src_path}: {e}")


def main():
    argv = sys.argv[1:]
    if not argv:
        print("Використання: python task1_copy_by_ext.py SRC_DIR [DST_DIR]")
        return

    src_dir = argv[0]
    dst_dir = argv[1] if len(argv) > 1 else "dist"

    if not os.path.isdir(src_dir):
        print(f"Вихідна директорія не існує: {src_dir}")
        return

    copy_files_recursive(src_dir, dst_dir)
    print(f"Файли рекурсивно скопійовано до {dst_dir}")


if __name__ == "__main__":
    main()
