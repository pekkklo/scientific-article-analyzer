from interface import create_interface
import sys


def main():
    if len(sys.argv) != 3:
        print("Использование: python main.py <chunk_size> <overlap>")
        return

    chunk_size = int(sys.argv[1])
    overlap_size = int(sys.argv[2])

    if chunk_size <= 0 or overlap_size < 0 or overlap_size >= chunk_size:
        print("Некорректные параметры чанкинга.")
        return

    app = create_interface(
        chunk_size=chunk_size,
        overlap=overlap_size
    )

    app.launch()


if __name__ == "__main__":
    main()