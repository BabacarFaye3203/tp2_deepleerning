import torch
from pathlib import Path


def save_model(model: torch.nn.Module, path: str) -> None:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    torch.save(model.state_dict(), p)


def load_model(model: torch.nn.Module, path: str, device: torch.device = None) -> torch.nn.Module:
    p = Path(path)
    if device is None:
        device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    state = torch.load(p, map_location=device)
    model.load_state_dict(state)
    model.to(device)
    model.eval()
    return model
