# modules/streamer/streamer.py — Module 5: Flask-SocketIO Streamer
#
# 1. Runs the simulation loop in a background thread
# 2. Broadcasts spike state every EMIT_INTERVAL_MS via WebSocket
# 3. Accepts start / stop / reset events from the browser

import time
import threading
import numpy as np
from flask import Flask
from flask_socketio import SocketIO, emit

from config import HOST, PORT, EMIT_INTERVAL_MS, NUM_NEURONS
from modules.retina.retina         import DigitalRetina
from modules.core.izhikevich_core  import IzhikevichCore
from modules.plasticity.plasticity import PlasticityEngine
from modules.hippocampus.hopfield  import HopfieldHippocampus
from templates import register_routes, get_template_context

app = Flask(__name__, template_folder="../../templates",
                      static_folder="../../static")
app.config["SECRET_KEY"] = "bse10k_secret"
socketio = SocketIO(app, cors_allowed_origins="*", async_mode="threading")


class SimState:
    running    = False
    tick_count = 0
    spike_rate = 0.0
    energy     = 0.0


sim         = SimState()
retina      = DigitalRetina()
core        = IzhikevichCore("regular_spiking")
plasticity  = PlasticityEngine(NUM_NEURONS)
hippocampus = HopfieldHippocampus()

_p = np.sign(np.random.rand(10, hippocampus.N) - 0.5).astype(np.float32)
_p[_p == 0] = 1.0
hippocampus.store_batch(_p)


def simulation_loop():
    retina.open()
    emit_interval_s = EMIT_INTERVAL_MS / 1000.0
    last_emit = time.time()
    while sim.running:
        t0 = time.perf_counter()
        retina_spikes  = retina.tick()
        external_input = retina_spikes[:NUM_NEURONS] * 15.0
        spikes         = core.tick(external_input)
        core.W         = plasticity.update(core.W, spikes, spikes)
        subset         = spikes[:hippocampus.N] * 2 - 1
        energy         = hippocampus.energy(subset)
        sim.tick_count += 1
        sim.spike_rate  = float(core.spike_rate())
        sim.energy      = float(energy)
        now = time.time()
        if now - last_emit >= emit_interval_s:
            socketio.emit("spike_state", {
                "tick":       sim.tick_count,
                "active":     np.where(spikes)[0].tolist(),
                "spike_rate": round(sim.spike_rate * 100, 2),
                "energy":     round(sim.energy, 4),
            })
            last_emit = now
        time.sleep(max(0.0, 0.001 - (time.perf_counter() - t0)))
    retina.close()


@socketio.on("connect")
def on_connect():
    print("[SocketIO] client connected")
    emit("status", {"running": sim.running, "tick": sim.tick_count})

@socketio.on("disconnect")
def on_disconnect():
    print("[SocketIO] client disconnected")

@socketio.on("start")
def on_start():
    if not sim.running:
        sim.running = True
        threading.Thread(target=simulation_loop, daemon=True).start()
        emit("status", {"running": True})

@socketio.on("stop")
def on_stop():
    sim.running = False
    emit("status", {"running": False})

@socketio.on("reset")
def on_reset():
    sim.running = False
    time.sleep(0.05)
    core.reset()
    plasticity.reset()
    sim.tick_count = 0
    emit("status", {"running": False, "tick": 0})


register_routes(app, sim, retina)
app.context_processor(get_template_context)


def run():
    socketio.run(app, host=HOST, port=PORT, debug=False)

if __name__ == "__main__":
    run()
