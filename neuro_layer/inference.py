import numpy as np

def predict_anomalies(telemetry_data):
    """
    MOCKUP: Menyimulasikan output probabilitas (0-1) dari AI untuk setiap aset.
    Semakin mendekati 1, semakin berisiko.
    """
    print("[NEURO LAYER] GNN memproses topologi dan menganalisis pola anomali...")
    num_assets = telemetry_data["n_line"]
    
    # AI menghasilkan skor acak (karena ini mockup)
    scores = np.random.uniform(0.1, 0.4, num_assets)
    
    # Kita paksa aset ke-7 dan ke-12 memiliki skor risiko tinggi dari AI
    if num_assets > 12:
        scores[7] = 0.88
        scores[12] = 0.95
        
    return scores