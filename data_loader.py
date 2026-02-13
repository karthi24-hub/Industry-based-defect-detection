"""
Dataset Loading and Preprocessing Module
Handles MVTec AD dataset and custom industrial images
"""

import torch
from torch.utils.data import Dataset, DataLoader
from torchvision import transforms
from PIL import Image
import os
import numpy as np
from typing import Tuple, List, Dict
import json

class IndustrialDefectDataset(Dataset):
    """
    Custom Dataset for Industrial Defect Detection
    Supports labeled and unlabeled data
    """
    
    def __init__(self, root_dir: str, mode: str = 'train', transform=None):
        """
        Args:
            root_dir: Root directory containing defect/normal/unlabeled folders
            mode: 'train', 'val', or 'unlabeled'
            transform: Optional transform to be applied on images
        """
        self.root_dir = root_dir
        self.mode = mode
        self.transform = transform or self.get_default_transforms()
        
        self.images = []
        self.labels = []
        self.is_labeled = []
        
        # Load dataset
        self._load_dataset()
        
        print(f"[{mode.upper()}] Loaded {len(self.images)} images")
        if mode != 'unlabeled':
            defect_count = sum(self.labels)
            normal_count = len(self.labels) - defect_count
            print(f"  - Defect: {defect_count}, Normal: {normal_count}")
    
    def _load_dataset(self):
        """Load images from directory structure"""
        
        if self.mode == 'unlabeled':
            # Load unlabeled images
            unlabeled_dir = os.path.join(self.root_dir, 'unlabeled')
            if os.path.exists(unlabeled_dir):
                for img_name in os.listdir(unlabeled_dir):
                    if img_name.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp')):
                        self.images.append(os.path.join(unlabeled_dir, img_name))
                        self.labels.append(-1)  # -1 for unlabeled
                        self.is_labeled.append(False)
        else:
            # Load labeled images
            # Defect images (label = 1)
            defect_dir = os.path.join(self.root_dir, 'defect')
            if os.path.exists(defect_dir):
                for img_name in os.listdir(defect_dir):
                    if img_name.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp')):
                        self.images.append(os.path.join(defect_dir, img_name))
                        self.labels.append(1)
                        self.is_labeled.append(True)
            
            # Normal images (label = 0)
            normal_dir = os.path.join(self.root_dir, 'normal')
            if os.path.exists(normal_dir):
                for img_name in os.listdir(normal_dir):
                    if img_name.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp')):
                        self.images.append(os.path.join(normal_dir, img_name))
                        self.labels.append(0)
                        self.is_labeled.append(True)
    
    def get_default_transforms(self):
        """Get default image transformations"""
        if self.mode == 'train':
            return transforms.Compose([
                transforms.Resize((224, 224)),
                transforms.RandomHorizontalFlip(p=0.5),
                transforms.RandomRotation(degrees=15),
                transforms.ColorJitter(brightness=0.2, contrast=0.2, saturation=0.2),
                transforms.ToTensor(),
                transforms.Normalize(mean=[0.485, 0.456, 0.406], 
                                   std=[0.229, 0.224, 0.225])
            ])
        else:
            return transforms.Compose([
                transforms.Resize((224, 224)),
                transforms.ToTensor(),
                transforms.Normalize(mean=[0.485, 0.456, 0.406], 
                                   std=[0.229, 0.224, 0.225])
            ])
    
    def __len__(self):
        return len(self.images)
    
    def __getitem__(self, idx):
        """Get a single image and label"""
        img_path = self.images[idx]
        label = self.labels[idx]
        
        # Load and transform image
        try:
            image = Image.open(img_path).convert('RGB')
            if self.transform:
                image = self.transform(image)
        except Exception as e:
            print(f"Error loading image {img_path}: {e}")
            # Return a blank image in case of error
            image = torch.zeros(3, 224, 224)
        
        return {
            'image': image,
            'label': torch.tensor(label, dtype=torch.long),
            'path': img_path,
            'is_labeled': self.is_labeled[idx]
        }


def get_mvtec_dataset(category: str = 'bottle', data_root: str = './mvtec_ad'):
    """
    Download and prepare MVTec AD dataset
    
    Args:
        category: Product category (bottle, cable, capsule, etc.)
        data_root: Root directory to save dataset
    
    Returns:
        Dictionary with train, val, and test datasets
    """
    print(f"\n{'='*60}")
    print(f"MVTec AD Dataset - {category.upper()}")
    print(f"{'='*60}")
    
    # MVTec AD dataset structure
    # mvtec_ad/
    #   bottle/
    #     train/
    #       good/
    #     test/
    #       good/
    #       broken_large/
    #       broken_small/
    #       contamination/
    
    dataset_path = os.path.join(data_root, category)
    
    if not os.path.exists(dataset_path):
        print(f"\n⚠️  Dataset not found at: {dataset_path}")
        print(f"\n📥 To download MVTec AD dataset:")
        print(f"   1. Visit: https://www.mvtec.com/company/research/datasets/mvtec-ad")
        print(f"   2. Download the '{category}' category")
        print(f"   3. Extract to: {dataset_path}")
        print(f"\n💡 Alternative: Use your custom dataset in 'dataset/' folder")
        print(f"   Structure:")
        print(f"   dataset/")
        print(f"     defect/     <- Put defect images here")
        print(f"     normal/     <- Put normal images here")
        print(f"     unlabeled/  <- Put unlabeled images here")
        print(f"{'='*60}\n")
        
        return None
    
    # Prepare train/val split from 'good' images
    train_good_path = os.path.join(dataset_path, 'train', 'good')
    test_path = os.path.join(dataset_path, 'test')
    
    print(f"✓ Dataset found!")
    print(f"  Train path: {train_good_path}")
    print(f"  Test path: {test_path}")
    
    return {
        'train_path': train_good_path,
        'test_path': test_path
    }


def create_dataloaders(
    dataset_root: str = './dataset',
    batch_size: int = 16,
    num_workers: int = 4,
    val_split: float = 0.2
) -> Dict[str, DataLoader]:
    """
    Create DataLoaders for training, validation, and unlabeled data
    
    Args:
        dataset_root: Root directory of dataset
        batch_size: Batch size for training
        num_workers: Number of worker processes for data loading
        val_split: Fraction of data to use for validation
    
    Returns:
        Dictionary containing train, val, and unlabeled DataLoaders
    """
    print(f"\n{'='*60}")
    print("Creating DataLoaders")
    print(f"{'='*60}")
    
    # Create datasets
    full_dataset = IndustrialDefectDataset(dataset_root, mode='train')
    
    # Train/Val split
    dataset_size = len(full_dataset)
    val_size = int(val_split * dataset_size)
    train_size = dataset_size - val_size
    
    train_dataset, val_dataset = torch.utils.data.random_split(
        full_dataset, [train_size, val_size]
    )
    
    # Unlabeled dataset
    unlabeled_dataset = IndustrialDefectDataset(dataset_root, mode='unlabeled')
    
    # Create DataLoaders
    train_loader = DataLoader(
        train_dataset,
        batch_size=batch_size,
        shuffle=True,
        num_workers=num_workers,
        pin_memory=True
    )
    
    val_loader = DataLoader(
        val_dataset,
        batch_size=batch_size,
        shuffle=False,
        num_workers=num_workers,
        pin_memory=True
    )
    
    unlabeled_loader = DataLoader(
        unlabeled_dataset,
        batch_size=batch_size,
        shuffle=False,
        num_workers=num_workers,
        pin_memory=True
    )
    
    print(f"\n✓ DataLoaders created:")
    print(f"  - Train: {len(train_dataset)} samples, {len(train_loader)} batches")
    print(f"  - Val: {len(val_dataset)} samples, {len(val_loader)} batches")
    print(f"  - Unlabeled: {len(unlabeled_dataset)} samples, {len(unlabeled_loader)} batches")
    print(f"{'='*60}\n")
    
    return {
        'train': train_loader,
        'val': val_loader,
        'unlabeled': unlabeled_loader,
        'train_dataset': train_dataset,
        'val_dataset': val_dataset,
        'unlabeled_dataset': unlabeled_dataset
    }


if __name__ == '__main__':
    """Test dataset loading"""
    
    print("\n" + "="*60)
    print("DATASET LOADER TEST")
    print("="*60)
    
    # Create dummy dataset structure
    os.makedirs('./dataset/defect', exist_ok=True)
    os.makedirs('./dataset/normal', exist_ok=True)
    os.makedirs('./dataset/unlabeled', exist_ok=True)
    
    print("\n✓ Dataset folders created:")
    print("  - dataset/defect/")
    print("  - dataset/normal/")
    print("  - dataset/unlabeled/")
    
    # Try to load MVTec AD
    mvtec_info = get_mvtec_dataset(category='bottle')
    
    # Try to create dataloaders
    try:
        dataloaders = create_dataloaders(dataset_root='./dataset', batch_size=8)
        print("\n✓ DataLoaders test successful!")
    except Exception as e:
        print(f"\n⚠️  DataLoaders test failed: {e}")
        print("   Add some images to dataset folders to test properly")
    
    print("\n" + "="*60)
    print("TEST COMPLETE")
    print("="*60 + "\n")
