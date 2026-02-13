"""
Vision Transformer Model for Industrial Defect Detection
With Attention Map Extraction for Active Learning
"""

import torch
import torch.nn as nn
from transformers import ViTModel, ViTConfig, ViTForImageClassification
import numpy as np
from typing import Dict, Tuple

class DefectDetectionViT(nn.Module):
    """
    Vision Transformer for Binary Defect Classification
    Extracts attention maps for uncertainty estimation
    """
    
    def __init__(
        self,
        num_classes: int = 2,
        pretrained: bool = True,
        model_name: str = 'google/vit-base-patch16-224',
        freeze_backbone: bool = False
    ):
        """
        Args:
            num_classes: Number of output classes (2 for binary: defect/normal)
            pretrained: Use pretrained weights
            model_name: HuggingFace model name
            freeze_backbone: Freeze backbone weights
        """
        super(DefectDetectionViT, self).__init__()
        
        print(f"\n{'='*60}")
        print(f"Initializing Vision Transformer")
        print(f"{'='*60}")
        print(f"Model: {model_name}")
        print(f"Classes: {num_classes}")
        print(f"Pretrained: {pretrained}")
        print(f"Freeze backbone: {freeze_backbone}")
        
        # Load ViT backbone
        if pretrained:
            self.vit = ViTModel.from_pretrained(model_name, output_attentions=True)
        else:
            config = ViTConfig.from_pretrained(model_name)
            self.vit = ViTModel(config)
        
        # Get hidden size
        self.hidden_size = self.vit.config.hidden_size
        
        # Freeze backbone if specified
        if freeze_backbone:
            for param in self.vit.parameters():
                param.requires_grad = False
        
        # Classification head
        self.classifier = nn.Sequential(
            nn.LayerNorm(self.hidden_size),
            nn.Dropout(0.1),
            nn.Linear(self.hidden_size, 512),
            nn.GELU(),
            nn.Dropout(0.1),
            nn.Linear(512, num_classes)
        )
        
        print(f"✓ Model initialized successfully")
        print(f"  Hidden size: {self.hidden_size}")
        print(f"  Total parameters: {sum(p.numel() for p in self.parameters()):,}")
        print(f"  Trainable parameters: {sum(p.numel() for p in self.parameters() if p.requires_grad):,}")
        print(f"{'='*60}\n")
    
    def forward(
        self, 
        pixel_values: torch.Tensor,
        return_attention: bool = False
    ) -> Dict[str, torch.Tensor]:
        """
        Forward pass
        
        Args:
            pixel_values: Input images [B, 3, 224, 224]
            return_attention: Whether to return attention maps
        
        Returns:
            Dictionary with logits and optionally attention maps
        """
        # Get ViT outputs with attention
        outputs = self.vit(
            pixel_values=pixel_values,
            output_attentions=True,
            return_dict=True
        )
        
        # Get [CLS] token representation
        cls_output = outputs.last_hidden_state[:, 0]  # [B, hidden_size]
        
        # Classification
        logits = self.classifier(cls_output)  # [B, num_classes]
        
        result = {
            'logits': logits,
            'probabilities': torch.softmax(logits, dim=1)
        }
        
        if return_attention:
            # Extract attention maps from all layers
            # attentions: tuple of [B, num_heads, num_patches, num_patches]
            result['attentions'] = outputs.attentions
        
        return result
    
    def extract_attention_maps(
        self, 
        pixel_values: torch.Tensor
    ) -> Tuple[torch.Tensor, torch.Tensor]:
        """
        Extract attention maps for active learning
        
        Args:
            pixel_values: Input images [B, 3, 224, 224]
        
        Returns:
            tuple: (attention_rollout, attention_entropy)
                - attention_rollout: [B, num_patches] aggregated attention
                - attention_entropy: [B] uncertainty scores
        """
        with torch.no_grad():
            outputs = self.forward(pixel_values, return_attention=True)
            attentions = outputs['attentions']  # tuple of [B, heads, patches, patches]
            
            # Attention Rollout: aggregate attention across layers
            # Start with identity matrix
            batch_size = pixel_values.size(0)
            num_patches = attentions[0].size(-1)
            
            # Average across heads
            attention_matrices = []
            for attn in attentions:
                # attn: [B, heads, patches, patches]
                attn_avg = attn.mean(dim=1)  # [B, patches, patches]
                attention_matrices.append(attn_avg)
            
            # Rollout: multiply attention matrices
            rollout = attention_matrices[0]
            for attn in attention_matrices[1:]:
                rollout = torch.matmul(rollout, attn)
            
            # Get attention to [CLS] token
            cls_attention = rollout[:, 0, 1:]  # [B, num_patches-1]
            
            # Normalize
            cls_attention = cls_attention / cls_attention.sum(dim=-1, keepdim=True)
            
            # Calculate entropy as uncertainty measure
            # H(p) = -sum(p * log(p))
            eps = 1e-8
            attention_entropy = -(cls_attention * torch.log(cls_attention + eps)).sum(dim=-1)
            
            return cls_attention, attention_entropy
    
    def get_prediction(
        self, 
        pixel_values: torch.Tensor,
        threshold: float = 0.5
    ) -> Dict[str, any]:
        """
        Get prediction with confidence
        
        Args:
            pixel_values: Input images [B, 3, 224, 224]
            threshold: Decision threshold
        
        Returns:
            Dictionary with predictions and confidence scores
        """
        with torch.no_grad():
            outputs = self.forward(pixel_values)
            probs = outputs['probabilities']
            
            # Get defect probability (class 1)
            defect_prob = probs[:, 1]
            
            # Binary prediction
            predictions = (defect_prob > threshold).long()
            
            # Confidence: max probability
            confidence = torch.max(probs, dim=1)[0]
            
            return {
                'predictions': predictions,
                'defect_probability': defect_prob,
                'confidence': confidence,
                'class_probabilities': probs
            }


def create_model(
    pretrained: bool = True,
    num_classes: int = 2,
    device: str = 'cuda' if torch.cuda.is_available() else 'cpu'
) -> DefectDetectionViT:
    """
    Create and initialize model
    
    Args:
        pretrained: Use pretrained weights
        num_classes: Number of output classes
        device: Device to load model on
    
    Returns:
        Initialized model on specified device
    """
    model = DefectDetectionViT(
        num_classes=num_classes,
        pretrained=pretrained,
        freeze_backbone=False
    )
    
    model = model.to(device)
    
    return model


if __name__ == '__main__':
    """Test model creation and forward pass"""
    
    print("\n" + "="*60)
    print("MODEL TEST")
    print("="*60)
    
    device = 'cuda' if torch.cuda.is_available() else 'cpu'
    print(f"\nDevice: {device}")
    
    # Create model
    model = create_model(pretrained=True, device=device)
    model.eval()
    
    # Create dummy input
    dummy_input = torch.randn(2, 3, 224, 224).to(device)
    
    # Test forward pass
    print("\n" + "-"*60)
    print("Testing forward pass...")
    outputs = model(dummy_input, return_attention=True)
    
    print(f"\nOutputs:")
    print(f"  Logits shape: {outputs['logits'].shape}")
    print(f"  Probabilities shape: {outputs['probabilities'].shape}")
    print(f"  Number of attention layers: {len(outputs['attentions'])}")
    print(f"  Attention shape (per layer): {outputs['attentions'][0].shape}")
    
    # Test attention extraction
    print("\n" + "-"*60)
    print("Testing attention extraction...")
    cls_attention, attention_entropy = model.extract_attention_maps(dummy_input)
    
    print(f"\nAttention maps:")
    print(f"  CLS attention shape: {cls_attention.shape}")
    print(f"  Attention entropy shape: {attention_entropy.shape}")
    print(f"  Entropy values: {attention_entropy}")
    
    # Test prediction
    print("\n" + "-"*60)
    print("Testing prediction...")
    predictions = model.get_prediction(dummy_input)
    
    print(f"\nPredictions:")
    print(f"  Binary predictions: {predictions['predictions']}")
    print(f"  Defect probability: {predictions['defect_probability']}")
    print(f"  Confidence: {predictions['confidence']}")
    
    print("\n" + "="*60)
    print("MODEL TEST COMPLETE")
    print("="*60 + "\n")
