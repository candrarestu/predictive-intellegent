import yaml
from scada_ingestion.telemetry_service import init_environment, get_realtime_data
from neuro_layer.inference import predict_anomalies
from symbolic_layer.physics_validator import validate_scores
from optimization.route_calculator import calculate_dijkstra_route

def run_pipeline():
    print("=== MEMULAI SISTEM PREDICTIVE RELIABILITY NEURO-SYMBOLIC AI ===\n")
    
    # 1. Baca Konfigurasi
    with open('config.yaml', 'r') as file:
        config = yaml.safe_load(file)
        
    # 2. Ingest Data SCADA (Simulasi via Grid2Op)
    env, obs = init_environment(config['environment_name'])
    telemetry_data = get_realtime_data(obs)
    
    # 3. Layer Neuro (Deteksi Anomali GNN)
    ai_scores = predict_anomalies(telemetry_data)
    
    # 4. Layer Symbolic (Validasi Fisika)
    valid_scores = validate_scores(
        ai_scores, 
        telemetry_data, 
        config['ai_threshold'], 
        config['physics_thermal_limit']
    )
    
    # 5. Optimasi Rute Traversal (Dijkstra)
    route = calculate_dijkstra_route(
        valid_scores, 
        config['start_node'], 
        config['target_node']
    )
    
    print("\n================ HASIL AKHIR ================")
    print(f"Rute Perjalanan Teknisi yang Direkomendasikan: {route}")
    print("=============================================\n")

if __name__ == "__main__":
    run_pipeline()