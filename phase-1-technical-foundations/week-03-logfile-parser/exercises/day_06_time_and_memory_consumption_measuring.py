import time
import tracemalloc
from pathlib import Path


def main():
    # Analyze log file with 1_000 lines
    file_path = Path("samples/2026-11-22-21-54-54_generated_entries.log")

    if not file_path.exists():
        print("Path does not exist")
        return

    # read()
    print("Measurements with read():")
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            start = time.perf_counter()
            tracemalloc.start()

            line = file.read()

            end = time.perf_counter()
            current, peak = tracemalloc.get_traced_memory()

            tracemalloc.stop()
            elapsed = end - start

            print(f"Time elapsed: {elapsed}")
            print("Memory consumption:")
            print(f"\tCurrent: {current} Bytes")
            print(f"\tPeak: {peak} Bytes")

    except FileNotFoundError as error:
        print(error)
        return
    except PermissionError as error:
        print(error)
        return
    except UnicodeDecodeError as error:
        print(error)
        return
    except OSError as error:
        print(error)
        return


    # readlines()
    print("\n\n")
    print("Measurements with readlines():")
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            start = time.perf_counter()
            tracemalloc.start()
    
            lines = file.readlines()
    
            end = time.perf_counter()
            current, peak = tracemalloc.get_traced_memory()
    
            tracemalloc.stop()
            elapsed = end - start
    
            print(f"Time elapsed: {elapsed}")
            print("Memory consumption:")
            print(f"\tCurrent: {current} Bytes")
            print(f"\tPeak: {peak} Bytes")
    
    except FileNotFoundError as error:
        print(error)
        return
    except PermissionError as error:
        print(error)
        return
    except UnicodeDecodeError as error:
        print(error)
        return
    except OSError as error:
        print(error)
        return


    # incrementally with for()
    print("\n\n")
    print("Measurements with incrementally for:")
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            start = time.perf_counter()
            tracemalloc.start()

            for line in file:
                pass

        
            end = time.perf_counter()
            current, peak = tracemalloc.get_traced_memory()
        
            tracemalloc.stop()
            elapsed = end - start
        
            print(f"Time elapsed: {elapsed}")
            print("Memory consumption:")
            print(f"\tCurrent: {current} Bytes")
            print(f"\tPeak: {peak} Bytes")
        
    except FileNotFoundError as error:
        print(error)
        return
    except PermissionError as error:
        print(error)
        return
    except UnicodeDecodeError as error:
        print(error)
        return
    except OSError as error:
        print(error)
        return






if __name__ == "__main__":
    main()