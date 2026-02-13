"""
Quick Start Script - Run Dashboard
"""

import os
import sys

def check_folders():
    """Create necessary folders if they don't exist"""
    folders = [
        'dataset/defect',
        'dataset/normal',
        'dataset/unlabeled',
        'checkpoints',
        'selected_for_labeling',
        'templates',
        'static'
    ]
    
    for folder in folders:
        os.makedirs(folder, exist_ok=True)
    
    print("✓ All folders created/verified")

def check_dependencies():
    """Check if required packages are installed"""
    required = {
        'torch': 'PyTorch',
        'transformers': 'HuggingFace Transformers',
        'flask': 'Flask'
    }
    
    missing = []
    for package, name in required.items():
        try:
            __import__(package)
        except ImportError:
            missing.append(name)
    
    if missing:
        print("\n⚠️  Missing dependencies:", ', '.join(missing))
        print("\nInstall with:")
        print("  pip install -r requirements.txt")
        return False
    
    print("✓ All dependencies installed")
    return True

def main():
    print("\n" + "="*60)
    print("Industrial Defect Detection System")
    print("Quick Start")
    print("="*60 + "\n")
    
    # Check folders
    check_folders()
    
    # Check dependencies
    if not check_dependencies():
        print("\nPlease install dependencies first!")
        return
    
    # Start dashboard
    print("\n" + "="*60)
    print("Starting Dashboard...")
    print("="*60 + "\n")
    
    from app import app
    app.run(debug=True, host='0.0.0.0', port=5000)

if __name__ == '__main__':
    main()
