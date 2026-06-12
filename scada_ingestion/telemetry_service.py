import grid2op

def init_environment(env_name):
    print(f"[SCADA] Menginisialisasi environment jaringan: {env_name}...")
    env = grid2op.make(env_name)
    env.seed(42) # Agar hasil simulasi konsisten
    obs = env.reset()
    return env, obs

def get_realtime_data(observation):
    """
    Menarik data telemetri (Beban termal, Tegangan, Arus).
    """
    telemetry = {
        "rho": observation.rho,       # Kapasitas beban termal jalur (%)
        "v_m": observation.v_ex,      # Tegangan
        "a_or": observation.a_or,     # Arus
        "n_line": observation.n_line  # Jumlah jalur/aset
    }
    print(f"[SCADA] Data ditarik dari {telemetry['n_line']} aset jaringan.")
    return telemetry