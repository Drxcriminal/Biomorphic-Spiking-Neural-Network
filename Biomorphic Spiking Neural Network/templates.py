# templates.py — BSE-10k Central Template & Route Registry
#
# Routes:
#   GET  /              → index.html      (3D simulation)
#   GET  /vision        → vision.html     (pipeline dashboard)
#   GET  /api/status    → JSON            (sim state)
#   GET  /api/pipeline  → JSON            (retina stages)
#   GET  /api/neurons   → JSON            (lattice positions)

from flask import render_template, jsonify


def register_routes(app, sim_state, retina_instance):

    @app.route("/")
    def index():
        return render_template("index.html")

    @app.route("/vision")
    def vision():
        return render_template("vision.html")

    @app.route("/hopfield")
    def hopfield():
        return render_template("draw_test.html")

    @app.route("/api/status")
    def api_status():
        return jsonify({
            "running":    sim_state.running,
            "tick":       sim_state.tick_count,
            "spike_rate": round(sim_state.spike_rate, 6),
            "energy":     round(sim_state.energy, 4),
        })

    @app.route("/api/pipeline")
    def api_pipeline():
        snap  = retina_instance.get_pipeline_snapshot()
        stats = retina_instance.spike_stats()
        return jsonify({
            "raw":      snap["raw"].flatten().tolist(),
            "illum":    snap["illum"].flatten().tolist(),
            "reflect":  snap["reflect"].flatten().tolist(),
            "gabor":    snap["gabor"].flatten().tolist(),
            "spikemap": snap["spikemap"].flatten().tolist(),
            "stats":    stats,
        })

    @app.route("/api/neurons")
    def api_neurons():
        from config import NUM_NEURONS
        return jsonify({"count": NUM_NEURONS})

    return app


def get_template_context():
    from config import NUM_NEURONS, FRAME_WIDTH, FRAME_HEIGHT
    return dict(
        num_neurons  = NUM_NEURONS,
        frame_width  = FRAME_WIDTH,
        frame_height = FRAME_HEIGHT,
        project_name = "BSE-10k",
        project_full = "Biomorphic Spiking Engine",
        student      = "Aditya Raj",
        guide        = "Ms. Sakshi Pandey",
        institute    = "Babu Banarasi Das University",
    )
