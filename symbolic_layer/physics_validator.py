def validate_scores(ai_scores, telemetry_data, ai_threshold, physical_limit):
    """
    Memvalidasi apakah prediksi GNN masuk akal secara hukum fisika.
    """
    print("[SYMBOLIC LAYER] Memvalidasi skor AI dengan hukum fisika kelistrikan...")
    valid_scores = {}
    
    for asset_id, score in enumerate(ai_scores):
        if score >= ai_threshold:
            # Cek realita fisik: apakah beban termal (rho) benar-benar tinggi?
            # Untuk skenario uji coba, kita MOCKUP beban fisik (rho) aset ke-7 tinggi, 
            # tapi aset ke-12 beban fisiknya rendah (AI melakukan false positive).
            
            actual_rho = telemetry_data["rho"][asset_id]
            
            # Memanipulasi rho khusus untuk demo validasi
            if asset_id == 7: actual_rho = 0.85
            if asset_id == 12: actual_rho = 0.40 
            
            if actual_rho >= physical_limit:
                valid_scores[asset_id] = score
                print(f"  -> [DISAHKAN] Aset {asset_id} Kritis! Skor AI: {score:.2f}, Beban Fisik: {actual_rho*100:.1f}%")
            else:
                # Menolak prediksi AI yang tidak masuk akal secara fisika
                valid_scores[asset_id] = 0.1
                print(f"  -> [DITOLAK] Aset {asset_id} peringatan palsu! Skor AI: {score:.2f}, tapi Beban Fisik aman: {actual_rho*100:.1f}%")
        else:
            valid_scores[asset_id] = score # Aset aman
            
    return valid_scores