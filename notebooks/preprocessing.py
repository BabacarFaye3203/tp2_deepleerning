import numpy as np
import pandas as pd
import torch

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.datasets import fetch_california_housing
from torch.utils.data import TensorDataset, DataLoader

# Fixer les seeds
torch.manual_seed(42)
np.random.seed(42)

def prepare_data():
    """Charge et prépare le dataset California Housing"""
    
    # Chargement
    housing = fetch_california_housing()
    df = pd.DataFrame(housing.data, columns=housing.feature_names)
    df["target"] = housing.target
    
    # Stratification
    df["target_bin"] = pd.cut(df["target"], bins=5, labels=False)
    
    # Split
    train_df, temp_df = train_test_split(
        df, test_size=0.30, random_state=42, stratify=df["target_bin"]
    )
    val_df, test_df = train_test_split(
        temp_df, test_size=0.50, random_state=42, stratify=temp_df["target_bin"]
    )
    
    print(f"Train: {len(train_df)}, Val: {len(val_df)}, Test: {len(test_df)}")
    
    # Séparation X/y
    X_train = train_df.drop(columns=["target", "target_bin"])
    y_train = train_df["target"]
    X_val = val_df.drop(columns=["target", "target_bin"])
    y_val = val_df["target"]
    X_test = test_df.drop(columns=["target", "target_bin"])
    y_test = test_df["target"]
    
    # Standardisation (une seule fois !)
    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train)
    X_val = scaler.transform(X_val)
    X_test = scaler.transform(X_test)
    
    # Conversion torch
    X_train_t = torch.tensor(X_train, dtype=torch.float32)
    X_val_t = torch.tensor(X_val, dtype=torch.float32)
    X_test_t = torch.tensor(X_test, dtype=torch.float32)
    
    y_train_t = torch.tensor(y_train.values, dtype=torch.float32).view(-1, 1)
    y_val_t = torch.tensor(y_val.values, dtype=torch.float32).view(-1, 1)
    y_test_t = torch.tensor(y_test.values, dtype=torch.float32).view(-1, 1)
    
    # DataLoaders
    train_loader = DataLoader(TensorDataset(X_train_t, y_train_t), batch_size=64, shuffle=True)
    val_loader = DataLoader(TensorDataset(X_val_t, y_val_t), batch_size=256, shuffle=False)
    test_loader = DataLoader(TensorDataset(X_test_t, y_test_t), batch_size=256, shuffle=False)
    
    return train_loader, val_loader, test_loader, scaler


if __name__ == "__main__":
    train_loader, val_loader, test_loader, scaler = prepare_data()
    
    # Test
    xb, yb = next(iter(train_loader))
    print(f"X batch shape: {xb.shape}")
    print(f"y batch shape: {yb.shape}")
    print(f"Mean: {xb.mean().item():.4f}")
    print(f"Std: {xb.std().item():.4f}")