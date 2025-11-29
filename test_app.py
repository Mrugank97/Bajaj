#!/usr/bin/env python
"""Test script for the BFHL Datathon OCR app"""

import sys
import os

# Add the project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_imports():
    """Test if all modules can be imported"""
    print("Testing imports...")
    try:
        from app.config import settings
        print("✓ Config imported successfully")
        print(f"  - APP_NAME: {settings.APP_NAME}")
        print(f"  - TEMP_DIR: {settings.TEMP_DIR}")
    except Exception as e:
        print(f"✗ Config import failed: {e}")
        return False

    try:
        from app.models.ocr_engine import OCREngine
        print("✓ OCREngine imported successfully")
    except Exception as e:
        print(f"✗ OCREngine import failed: {e}")
        return False

    try:
        from app.models.layout_analyzer import LayoutAnalyzer
        print("✓ LayoutAnalyzer imported successfully")
    except Exception as e:
        print(f"✗ LayoutAnalyzer import failed: {e}")
        return False

    try:
        from app.models.table_extractor import TableExtractor
        print("✓ TableExtractor imported successfully")
    except Exception as e:
        print(f"✗ TableExtractor import failed: {e}")
        return False

    try:
        from app.models.fraud_detector import FraudDetector
        print("✓ FraudDetector imported successfully")
    except Exception as e:
        print(f"✗ FraudDetector import failed: {e}")
        return False

    try:
        from app.models.postprocessor import PostProcessor
        print("✓ PostProcessor imported successfully")
    except Exception as e:
        print(f"✗ PostProcessor import failed: {e}")
        return False

    try:
        from app.main import app
        print("✓ FastAPI app imported successfully")
        print(f"  - Routes: {len(app.routes)}")
        for route in app.routes:
            print(f"    - {route.path}: {route.methods}")
    except Exception as e:
        print(f"✗ FastAPI app import failed: {e}")
        return False

    return True

def test_schema():
    """Test the schema models"""
    print("\nTesting schema models...")
    try:
        from app.utils.schema import LineItem, BoundingBox, ExtractionResult
        print("✓ Schema models imported successfully")
        
        # Test creating a BoundingBox
        bbox = BoundingBox(x1=0, y1=0, x2=100, y2=100)
        print(f"  - Created BoundingBox: {bbox}")
        
        # Test creating a LineItem
        item = LineItem(
            page_index=0,
            description="Test Item",
            amount=100.50,
            currency="INR"
        )
        print(f"  - Created LineItem: {item}")
        
        return True
    except Exception as e:
        print(f"✗ Schema test failed: {e}")
        return False

if __name__ == "__main__":
    print("=" * 60)
    print("BFHL Datathon OCR - Application Test")
    print("=" * 60)

    all_pass = True
    
    if not test_imports():
        all_pass = False
    
    if not test_schema():
        all_pass = False

    print("\n" + "=" * 60)
    if all_pass:
        print("✓ All tests passed!")
        print("=" * 60)
        sys.exit(0)
    else:
        print("✗ Some tests failed")
        print("=" * 60)
        sys.exit(1)
