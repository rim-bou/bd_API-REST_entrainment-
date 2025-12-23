from pathlib import Path
import pandas as pd

from app.database import engine
from app.models import Base

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "data.csv"

def main():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

    df = pd.read_csv(DATA_PATH)
    df.columns = [c.strip() for c in df.columns]

    if "nationalité_francaise" in df.columns and "nationalite_francaise" not in df.columns:
        df = df.rename(columns={"nationalité_francaise": "nationalite_francaise"})

    for c in df.select_dtypes(include=["object"]).columns:
        df[c] = df[c].astype(str).str.strip()

    for c in ["age","revenu_estime_mois","taille","poids","historique_credits","risque_personnel","score_credit","loyer_mensuel","montant_pret"]:
        if c in df.columns:
            df[c] = pd.to_numeric(df[c], errors="coerce")

    expected = {
        "nom","prenom","age","taille","poids","sexe","sport_licence","niveau_etude","region",
        "smoker","nationalite_francaise","revenu_estime_mois","situation_familiale",
        "historique_credits","risque_personnel","date_creation_compte",
        "score_credit","loyer_mensuel","montant_pret"
    }
    df = df[[c for c in df.columns if c in expected]]

    with engine.begin() as conn:
        df.to_sql("clients", con=conn, if_exists="append", index=False)

    print("OK: fastia.db created and CSV loaded")

if __name__ == "__main__":
    main()
