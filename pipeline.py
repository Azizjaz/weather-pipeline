import requests
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

# --- CONFIGURATION DES VILLES ---
VILLES = {
    "Paris": {"latitude": 48.8566, "longitude": 2.3522},
    "Londres": {"latitude": 51.5074, "longitude": -0.1278},
    "Tunis": {"latitude": 36.8065, "longitude": 10.1815}
}

# --- EXTRACTION ---
def extract(ville, coords):
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": coords["latitude"],
        "longitude": coords["longitude"],
        "hourly": "temperature_2m,precipitation,windspeed_10m",
        "forecast_days": 7
    }
    response = requests.get(url, params=params)
    data = response.json()
    return data

# --- TRANSFORMATION ---
def transform(data, ville):
    hourly = data["hourly"]
    df = pd.DataFrame({
        "datetime": hourly["time"],
        "temperature_c": hourly["temperature_2m"],
        "precipitation_mm": hourly["precipitation"],
        "windspeed_kmh": hourly["windspeed_10m"]
    })
    df["datetime"] = pd.to_datetime(df["datetime"])
    df["date"] = df["datetime"].dt.date
    df["hour"] = df["datetime"].dt.hour
    df["ville"] = ville
    return df

# --- RAPPORT STATISTIQUE ---
def rapport(df):
    print("\n RAPPORT STATISTIQUE")
    print("=" * 40)
    for ville in df["ville"].unique():
        subset = df[df["ville"] == ville]
        print(f"\n {ville}")
        print(f"   Température moyenne : {subset['temperature_c'].mean():.1f}°C")
        print(f"   Température min     : {subset['temperature_c'].min():.1f}°C")
        print(f"   Température max     : {subset['temperature_c'].max():.1f}°C")
        print(f"   Précipitations tot  : {subset['precipitation_mm'].sum():.1f}mm")
        print(f"   Vent moyen          : {subset['windspeed_kmh'].mean():.1f}km/h")

# --- VISUALISATION ---
def visualiser(df):
    fig, axes = plt.subplots(3, 1, figsize=(12, 10))
    fig.suptitle("Prévisions Météo 7 jours — Paris, Londres, Tunis", fontsize=14)

    couleurs = {"Paris": "blue", "Londres": "green", "Tunis": "red"}

    for ville in df["ville"].unique():
        subset = df[df["ville"] == ville]
        daily = subset.groupby("date").agg({
            "temperature_c": "mean",
            "precipitation_mm": "sum",
            "windspeed_kmh": "mean"
        }).reset_index()

        axes[0].plot(daily["date"], daily["temperature_c"],
                    label=ville, color=couleurs[ville], marker="o")
        axes[1].bar([str(d) for d in daily["date"]],
                   daily["precipitation_mm"],
                   label=ville, color=couleurs[ville], alpha=0.6)
        axes[2].plot(daily["date"], daily["windspeed_kmh"],
                    label=ville, color=couleurs[ville], marker="s")

    axes[0].set_title("Température moyenne (°C)")
    axes[0].legend()
    axes[0].grid(True)

    axes[1].set_title("Précipitations totales (mm)")
    axes[1].legend()
    axes[1].tick_params(axis='x', rotation=45)

    axes[2].set_title("Vitesse du vent moyenne (km/h)")
    axes[2].legend()
    axes[2].grid(True)

    plt.tight_layout()
    filename = f"weather_chart_{datetime.now().strftime('%Y%m%d')}.png"
    plt.savefig(filename, dpi=150)
    print(f"\n Graphique sauvegardé : {filename}")
    plt.show()

# --- CHARGEMENT ---
def load(df):
    filename = f"weather_data_{datetime.now().strftime('%Y%m%d')}.csv"
    df.to_csv(filename, index=False)
    print(f" {len(df)} lignes sauvegardées dans {filename}")

# --- PIPELINE PRINCIPAL ---
if __name__ == "__main__":
    all_data = []

    for ville, coords in VILLES.items():
        print(f" Extraction {ville}...")
        raw = extract(ville, coords)
        df = transform(raw, ville)
        all_data.append(df)

    df_final = pd.concat(all_data, ignore_index=True)

    print(" Chargement dans CSV...")
    load(df_final)

    rapport(df_final)

    print("\n Génération des graphiques...")
    visualiser(df_final)

    print("\n Pipeline complet terminé !")