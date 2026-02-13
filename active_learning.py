"""
Attention-Driven Active Learning Module
Uses self-attention entropy for uncertainty estimation
"""

import torch
import torch.nn as nn
from torch.utils.data import DataLoader, Subset
import numpy as np
from typing import List, Tuple, Dict
import os
import shutil
from tqdm import tqdm

class ActiveLearningManager:
    """
    Manages attention-driven active learning loop
    """
    
    def __init__(
        self,
        model: nn.Module,
        device: str = 'cuda' if torch.cuda.is_available() else 'cpu'
    ):
        """
        Args:
            model: Trained model with attention extraction capability
            device: Device for computation
        """
        self.model = model
        self.device = device
        self.iteration = 0
        
        # History tracking
        self.uncertainty_history = []
        self.selected_samples_history = []
        
        print(f"\n{'='*60}")
        print("Active Learning Manager Initialized")
        print(f"{'='*60}")
        print(f"Device: {device}")
        print(f"{'='*60}\n")
    
    def compute_uncertainty_scores(
        self,
        unlabeled_loader: DataLoader,
        method: str = 'attention_entropy'
    ) -> np.ndarray:
        """
        Compute uncertainty scores for unlabeled samples
        
        Args:
            unlabeled_loader: DataLoader for unlabeled samples
            method: Uncertainty estimation method
                - 'attention_entropy': Use self-attention entropy
                - 'prediction_entropy': Use prediction entropy
                - 'combined': Combine both
        
        Returns:
            Array of uncertainty scores [num_samples]
        """
        print(f"\n{'='*60}")
        print(f"Computing Uncertainty Scores - {method}")
        print(f"{'='*60}")
        
        self.model.eval()
        uncertainty_scores = []
        sample_paths = []
        
        with torch.no_grad():
            for batch in tqdm(unlabeled_loader, desc="Processing unlabeled samples"):
                images = batch['image'].to(self.device)
                paths = batch['path']
                
                if method == 'attention_entropy':
                    # Use attention entropy
                    _, attn_entropy = self.model.extract_attention_maps(images)
                    scores = attn_entropy.cpu().numpy()
                
                elif method == 'prediction_entropy':
                    # Use prediction entropy
                    outputs = self.model(images)
                    probs = outputs['probabilities']
                    
                    # H(p) = -sum(p * log(p))
                    eps = 1e-8
                    pred_entropy = -(probs * torch.log(probs + eps)).sum(dim=-1)
                    scores = pred_entropy.cpu().numpy()
                
                elif method == 'combined':
                    # Combine attention and prediction entropy
                    _, attn_entropy = self.model.extract_attention_maps(images)
                    outputs = self.model(images)
                    probs = outputs['probabilities']
                    
                    eps = 1e-8
                    pred_entropy = -(probs * torch.log(probs + eps)).sum(dim=-1)
                    
                    # Weighted combination
                    scores = (0.6 * attn_entropy + 0.4 * pred_entropy).cpu().numpy()
                
                else:
                    raise ValueError(f"Unknown method: {method}")
                
                uncertainty_scores.extend(scores)
                sample_paths.extend(paths)
        
        uncertainty_scores = np.array(uncertainty_scores)
        
        # Store for history
        self.uncertainty_history.append({
            'iteration': self.iteration,
            'scores': uncertainty_scores,
            'paths': sample_paths
        })
        
        print(f"\n✓ Computed {len(uncertainty_scores)} uncertainty scores")
        print(f"  Mean: {uncertainty_scores.mean():.4f}")
        print(f"  Std: {uncertainty_scores.std():.4f}")
        print(f"  Min: {uncertainty_scores.min():.4f}")
        print(f"  Max: {uncertainty_scores.max():.4f}")
        print(f"{'='*60}\n")
        
        return uncertainty_scores
    
    def select_samples_for_labeling(
        self,
        uncertainty_scores: np.ndarray,
        sample_paths: List[str],
        k: int = 100,
        strategy: str = 'top_k'
    ) -> List[str]:
        """
        Select K most uncertain samples for human labeling
        
        Args:
            uncertainty_scores: Uncertainty scores array
            sample_paths: Paths to corresponding samples
            k: Number of samples to select
            strategy: Selection strategy
                - 'top_k': Select top K most uncertain
                - 'random': Random sampling
                - 'stratified': Stratified sampling by uncertainty
        
        Returns:
            List of selected sample paths
        """
        print(f"\n{'='*60}")
        print(f"Selecting Samples for Labeling - {strategy}")
        print(f"{'='*60}")
        
        k = min(k, len(uncertainty_scores))
        
        if strategy == 'top_k':
            # Select top K most uncertain samples
            top_k_indices = np.argsort(uncertainty_scores)[-k:][::-1]
            selected_paths = [sample_paths[i] for i in top_k_indices]
            selected_scores = uncertainty_scores[top_k_indices]
        
        elif strategy == 'random':
            # Random sampling
            indices = np.random.choice(len(uncertainty_scores), k, replace=False)
            selected_paths = [sample_paths[i] for i in indices]
            selected_scores = uncertainty_scores[indices]
        
        elif strategy == 'stratified':
            # Stratified sampling across uncertainty ranges
            quantiles = [0, 0.33, 0.67, 1.0]
            samples_per_stratum = k // (len(quantiles) - 1)
            
            selected_paths = []
            selected_indices = []
            
            for i in range(len(quantiles) - 1):
                lower = np.quantile(uncertainty_scores, quantiles[i])
                upper = np.quantile(uncertainty_scores, quantiles[i+1])
                
                mask = (uncertainty_scores >= lower) & (uncertainty_scores <= upper)
                stratum_indices = np.where(mask)[0]
                
                if len(stratum_indices) > 0:
                    n_select = min(samples_per_stratum, len(stratum_indices))
                    selected = np.random.choice(stratum_indices, n_select, replace=False)
                    selected_indices.extend(selected)
            
            selected_paths = [sample_paths[i] for i in selected_indices]
            selected_scores = uncertainty_scores[selected_indices]
        
        else:
            raise ValueError(f"Unknown strategy: {strategy}")
        
        # Store selection history
        self.selected_samples_history.append({
            'iteration': self.iteration,
            'paths': selected_paths,
            'scores': selected_scores
        })
        
        print(f"\n✓ Selected {len(selected_paths)} samples")
        print(f"  Uncertainty range: [{selected_scores.min():.4f}, {selected_scores.max():.4f}]")
        print(f"  Mean uncertainty: {selected_scores.mean():.4f}")
        print(f"{'='*60}\n")
        
        return selected_paths
    
    def save_selected_samples(
        self,
        selected_paths: List[str],
        output_dir: str = './selected_for_labeling'
    ):
        """
        Save selected samples to a directory for labeling
        
        Args:
            selected_paths: Paths to selected samples
            output_dir: Output directory
        """
        print(f"\n{'='*60}")
        print("Saving Selected Samples")
        print(f"{'='*60}")
        
        # Create output directory
        iteration_dir = os.path.join(output_dir, f'iteration_{self.iteration}')
        os.makedirs(iteration_dir, exist_ok=True)
        
        # Copy selected samples
        for i, src_path in enumerate(selected_paths):
            filename = f"sample_{i:04d}_{os.path.basename(src_path)}"
            dst_path = os.path.join(iteration_dir, filename)
            shutil.copy2(src_path, dst_path)
        
        print(f"\n✓ Saved {len(selected_paths)} samples to:")
        print(f"  {iteration_dir}")
        print(f"\n📝 Next steps:")
        print(f"  1. Label the images in the folder")
        print(f"  2. Move to dataset/defect/ or dataset/normal/")
        print(f"  3. Re-run training with updated dataset")
        print(f"{'='*60}\n")
    
    def active_learning_loop(
        self,
        unlabeled_loader: DataLoader,
        k: int = 100,
        method: str = 'attention_entropy',
        strategy: str = 'top_k',
        save_dir: str = './selected_for_labeling'
    ) -> List[str]:
        """
        Execute one iteration of active learning loop
        
        Args:
            unlabeled_loader: DataLoader for unlabeled data
            k: Number of samples to select
            method: Uncertainty estimation method
            strategy: Sample selection strategy
            save_dir: Directory to save selected samples
        
        Returns:
            List of selected sample paths
        """
        print(f"\n{'#'*60}")
        print(f"ACTIVE LEARNING ITERATION {self.iteration}")
        print(f"{'#'*60}\n")
        
        # Step 1: Compute uncertainty scores
        uncertainty_scores = self.compute_uncertainty_scores(
            unlabeled_loader, 
            method=method
        )
        
        # Get sample paths from dataset
        sample_paths = []
        for batch in unlabeled_loader:
            sample_paths.extend(batch['path'])
        
        # Step 2: Select samples
        selected_paths = self.select_samples_for_labeling(
            uncertainty_scores,
            sample_paths,
            k=k,
            strategy=strategy
        )
        
        # Step 3: Save selected samples
        self.save_selected_samples(selected_paths, save_dir)
        
        # Increment iteration
        self.iteration += 1
        
        print(f"\n{'#'*60}")
        print(f"ITERATION {self.iteration - 1} COMPLETE")
        print(f"{'#'*60}\n")
        
        return selected_paths


if __name__ == '__main__':
    """Test active learning module"""
    
    from model import create_model
    from data_loader import create_dataloaders
    
    print("\n" + "="*60)
    print("ACTIVE LEARNING TEST")
    print("="*60)
    
    # Create model
    device = 'cuda' if torch.cuda.is_available() else 'cpu'
    model = create_model(pretrained=True, device=device)
    model.eval()
    
    # Create dataloaders (will be empty initially)
    try:
        dataloaders = create_dataloaders(dataset_root='./dataset', batch_size=8)
        unlabeled_loader = dataloaders['unlabeled']
        
        if len(unlabeled_loader) > 0:
            # Initialize active learning manager
            al_manager = ActiveLearningManager(model, device)
            
            # Run one iteration
            selected = al_manager.active_learning_loop(
                unlabeled_loader,
                k=10,
                method='attention_entropy',
                strategy='top_k'
            )
            
            print(f"\n✓ Active learning test successful!")
            print(f"  Selected {len(selected)} samples")
        else:
            print("\n⚠️  No unlabeled data found")
            print("   Add images to dataset/unlabeled/ to test active learning")
    
    except Exception as e:
        print(f"\n⚠️  Active learning test failed: {e}")
    
    print("\n" + "="*60)
    print("TEST COMPLETE")
    print("="*60 + "\n")
