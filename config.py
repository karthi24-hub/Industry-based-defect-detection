"""
Configuration File for Industrial Defect Detection System
Edit these settings to customize the system
"""

# ============================================================================
# DATASET CONFIGURATION
# ============================================================================

DATASET_CONFIG = {
    # Dataset root directory
    'dataset_root': './dataset',
    
    # MVTec AD dataset settings (if using MVTec)
    'mvtec_root': './mvtec_ad',
    'mvtec_category': 'bottle',  # Options: bottle, cable, capsule, etc.
    
    # Image settings
    'image_size': (224, 224),
    'image_extensions': ['.png', '.jpg', '.jpeg', '.bmp'],
    
    # Train/validation split
    'val_split': 0.2,  # 20% for validation
    
    # Data augmentation
    'augmentation': {
        'horizontal_flip': 0.5,
        'rotation_degrees': 15,
        'color_jitter': {
            'brightness': 0.2,
            'contrast': 0.2,
            'saturation': 0.2
        }
    }
}


# ============================================================================
# MODEL CONFIGURATION
# ============================================================================

MODEL_CONFIG = {
    # Model architecture
    'model_name': 'google/vit-base-patch16-224',
    # Alternatives:
    # - 'google/vit-large-patch16-224'
    # - 'google/vit-base-patch32-224'
    
    # Number of classes
    'num_classes': 2,  # Binary: Defect vs Normal
    
    # Use pretrained weights
    'pretrained': True,
    
    # Freeze backbone during training
    'freeze_backbone': False,
    
    # Device
    'device': 'cuda',  # Options: 'cuda', 'cpu', 'auto'
}


# ============================================================================
# TRAINING CONFIGURATION
# ============================================================================

TRAINING_CONFIG = {
    # Training parameters
    'batch_size': 16,
    'num_epochs': 50,
    'learning_rate': 1e-4,
    'weight_decay': 0.01,
    
    # Data loading
    'num_workers': 4,  # Parallel data loading
    'pin_memory': True,  # Faster GPU transfer
    
    # Learning rate scheduler
    'scheduler': 'cosine',  # Options: 'cosine', 'step', None
    
    # Checkpointing
    'save_dir': './checkpoints',
    'save_every_n_epochs': 10,
    'save_best_only': False,
    
    # Early stopping
    'early_stopping': {
        'enabled': False,
        'patience': 10,
        'min_delta': 0.001
    }
}


# ============================================================================
# ACTIVE LEARNING CONFIGURATION
# ============================================================================

ACTIVE_LEARNING_CONFIG = {
    # Number of samples to select per iteration
    'samples_per_iteration': 100,
    
    # Uncertainty estimation method
    'uncertainty_method': 'attention_entropy',
    # Options:
    # - 'attention_entropy': Use self-attention entropy
    # - 'prediction_entropy': Use prediction entropy
    # - 'combined': Weighted combination
    
    # Sample selection strategy
    'selection_strategy': 'top_k',
    # Options:
    # - 'top_k': Select top K most uncertain
    # - 'random': Random sampling
    # - 'stratified': Stratified by uncertainty
    
    # Output directory
    'output_dir': './selected_for_labeling',
    
    # Combined method weights (if using 'combined')
    'entropy_weights': {
        'attention': 0.6,
        'prediction': 0.4
    }
}


# ============================================================================
# INFERENCE CONFIGURATION
# ============================================================================

INFERENCE_CONFIG = {
    # Model checkpoint path
    'model_path': './checkpoints/best_model.pth',
    
    # Decision threshold
    'threshold': 0.5,  # Probability threshold for defect classification
    
    # Device
    'device': 'cuda',  # Options: 'cuda', 'cpu', 'auto'
    
    # Batch processing
    'batch_size': 32,
    
    # Performance
    'use_fp16': False,  # Use half precision for faster inference
}


# ============================================================================
# ARDUINO CONFIGURATION
# ============================================================================

ARDUINO_CONFIG = {
    # Serial port (None = auto-detect)
    'port': None,  # e.g., 'COM3' on Windows, '/dev/ttyUSB0' on Linux
    
    # Communication settings
    'baudrate': 9600,
    'timeout': 1,
    
    # Servo positions (degrees)
    'positions': {
        'defect': 0,     # Rotate left for defect
        'normal': 180,   # Rotate right for normal
        'neutral': 90    # Center position
    },
    
    # Timing
    'sort_delay': 1.0,   # Seconds to wait after sorting
    'reset_delay': 0.5,  # Seconds to wait after reset
}


# ============================================================================
# DASHBOARD CONFIGURATION
# ============================================================================

DASHBOARD_CONFIG = {
    # Server settings
    'host': '0.0.0.0',  # Listen on all interfaces
    'port': 5000,
    'debug': True,
    
    # Update intervals
    'stats_update_interval': 5,  # Seconds
    
    # Display settings
    'max_recent_results': 100,
}


# ============================================================================
# LOGGING CONFIGURATION
# ============================================================================

LOGGING_CONFIG = {
    # Log level
    'level': 'INFO',  # Options: DEBUG, INFO, WARNING, ERROR, CRITICAL
    
    # Log file
    'log_file': './logs/system.log',
    
    # Log format
    'format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    
    # Console logging
    'console': True,
}


# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def get_config(section=None):
    """
    Get configuration section or all configs
    
    Args:
        section: Config section name (e.g., 'MODEL_CONFIG')
                If None, returns all configs
    
    Returns:
        Configuration dictionary
    """
    all_configs = {
        'DATASET': DATASET_CONFIG,
        'MODEL': MODEL_CONFIG,
        'TRAINING': TRAINING_CONFIG,
        'ACTIVE_LEARNING': ACTIVE_LEARNING_CONFIG,
        'INFERENCE': INFERENCE_CONFIG,
        'ARDUINO': ARDUINO_CONFIG,
        'DASHBOARD': DASHBOARD_CONFIG,
        'LOGGING': LOGGING_CONFIG
    }
    
    if section:
        return all_configs.get(section.upper(), {})
    return all_configs


def print_config(section=None):
    """Print configuration in readable format"""
    import json
    
    config = get_config(section)
    print("\n" + "="*60)
    if section:
        print(f"{section.upper()} CONFIGURATION")
    else:
        print("ALL CONFIGURATIONS")
    print("="*60)
    print(json.dumps(config, indent=2))
    print("="*60 + "\n")


if __name__ == '__main__':
    """Print all configurations"""
    print_config()
