import pandas as pd
import numpy as np

def run_psychometric_analysis(file_path):
    # 1. Carga de datos
    df = pd.read_csv(file_path)
    print("--- Dataset Loaded Successfully ---")

    # 2. Análisis de Correlación (Validez Externa)
    # Calculamos la relación entre Resiliencia y Bienestar/Afecto
    correlations = df.corr()
    resilience_corr = correlations['TOTAL_CDRISC10']
    
    print("\n[Validity Evidence - Pearson Correlations]")
    print(f"Correlation with Life Satisfaction (SWLS): {resilience_corr['TOTAL_SWLS']:.3f}")
    print(f"Correlation with Positive Affect: {resilience_corr['TOTAL_AFECTO_POSITIVO']:.3f}")
    print(f"Correlation with Negative Affect: {resilience_corr['TOTAL_AFECTO_NEGATIVO']:.3f}")

    # 3. Baremación y Tipificación
    mean = df['TOTAL_CDRISC10'].mean()
    std_dev = df['TOTAL_CDRISC10'].std()

    print("\n[Normative Data]")
    print(f"Sample Mean: {mean:.2f}")
    print(f"Standard Deviation: {std_dev:.2f}")

    # Ejemplo de cálculo de Puntuación Z para un nuevo sujeto
    def calculate_z(raw_score):
        return (raw_score - mean) / std_dev

    example_score = 26
    print(f"\nExample: A raw score of {example_score} corresponds to a Z-score of: {calculate_z(example_score):.3f}")

if __name__ == "__main__":
    # Nombre de tu archivo CSV subido
    run_psychometric_analysis('DATOS ESTUDIO 1 AAE3.csv')
