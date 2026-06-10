# Cellule 1 : Imports
import sys
sys.path.append('..')

import torch
from models.deep_ffn import DeepFFN
from notebooks.preprocessing import prepare_data

# Cellule 2 : Chargement des données
train_loader, val_loader, test_loader, scaler = prepare_data()

# Cellule 3 : Test du modèle
print("="*50)
print("Test de DeepFFN")
print("="*50)

model = DeepFFN(
    input_dim=8,
    hidden_dims=[128, 64, 32],
    output_dim=1,
    activation='relu',
    use_bn=True,
    dropout_rate=0.2
)

print(model)
print(f"\nParamètres entraînables : {model.count_parameters():,}")

# Cellule 4 : Forward pass test
xb, yb = next(iter(train_loader))
out = model(xb)

print(f"\nInput shape : {xb.shape}")
print(f"Output shape: {out.shape}")
print(f"Output range: [{out.min().item():.3f}, {out.max().item():.3f}]")

# Cellule 5 : Vérification des dimensions
assert xb.shape == (64, 8), "Erreur dimension input"
assert out.shape == (64, 1), "Erreur dimension output"
print("\n Tous les tests passent !")