# main.py — BSE-10k Entry Point

from modules.streamer.streamer import run

if __name__ == "__main__":
    print("=" * 55)
    print("  BSE-10k: Biomorphic Spiking Engine")
    print("  Aditya Raj | BCA | BBDU")
    print("=" * 55)
    print("  Simulation   →  http://localhost:5000")
    print("  Vision Intel →  http://localhost:5000/vision")
    print("  Press Ctrl+C to stop")
    print("=" * 55)
    run()
