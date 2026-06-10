import torch
import torch.nn as nn


class DeepFFN(nn.Module):
    """
    MLP profond configurable :
    - hidden_dims dynamiques
    - BatchNorm optionnel
    - Dropout
    - Activations multiples
    - Init He / Xavier
    """

    def __init__(
        self,
        input_dim=8,
        hidden_dims=[128, 64, 32],
        output_dim=1,
        activation="relu",
        use_bn=True,
        dropout_rate=0.2
    ):
        super().__init__()

        self.activation_name = activation
        self.use_bn = use_bn
        self.dropout_rate = dropout_rate

        layers = []
        dims = [input_dim] + hidden_dims

        for i in range(len(hidden_dims)):
            layers.append(nn.Linear(dims[i], dims[i+1]))

            if use_bn:
                layers.append(nn.BatchNorm1d(dims[i+1]))

            layers.append(self._get_activation(activation))

            if dropout_rate > 0:
                layers.append(nn.Dropout(dropout_rate))

        self.layers = nn.ModuleList(layers)
        self.output_layer = nn.Linear(hidden_dims[-1], output_dim)

        self._init_weights()

    def _get_activation(self, name):
        """Retourne le module d'activation correspondant"""
        activations = {
            "relu": nn.ReLU(),
            "tanh": nn.Tanh(),
            "leaky_relu": nn.LeakyReLU(0.01),
            "elu": nn.ELU(),
            "selu": nn.SELU()
        }
        return activations.get(name, nn.ReLU())

    def _init_weights(self):
        """Initialisation He pour ReLU/LeakyReLU/ELU, Xavier pour les autres"""
        for m in self.modules():
            if isinstance(m, nn.Linear):
                if self.activation_name in ["relu", "leaky_relu", "elu"]:
                    nn.init.kaiming_normal_(m.weight, mode='fan_in', nonlinearity='relu')
                else:
                    nn.init.xavier_uniform_(m.weight)
                
                if m.bias is not None:
                    nn.init.zeros_(m.bias)

    def forward(self, x):
        """Forward pass"""
        for layer in self.layers:
            x = layer(x)
        return self.output_layer(x)
    
    def count_parameters(self):
        """Compte le nombre de paramètres entraînables"""
        return sum(p.numel() for p in self.parameters() if p.requires_grad)


# Test direct du modèle
if __name__ == "__main__":
    model = DeepFFN()
    print(model)
    print(f"\nParamètres entraînables : {model.count_parameters():,}")
    
    # Test forward
    x_test = torch.randn(64, 8)
    out = model(x_test)
    print(f"Output shape: {out.shape}")