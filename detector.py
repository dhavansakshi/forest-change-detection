"""
Forest Change Detection Algorithm
===================================

This module implements advanced image analysis for detecting forest changes
using HSV color space analysis and vegetation masking techniques.

Algorithm Overview:
1. Load and normalize satellite images
2. Convert RGB to HSV color space (better for vegetation detection)
3. Apply green color range masking in HSV space
4. Generate binary vegetation masks
5. Calculate percentage coverage and changes
6. Classify results (Deforestation/Afforestation/Stable)

Author: BCS Final Year Project
Version: 1.0.0
"""

from pathlib import Path
import numpy as np
from PIL import Image

# Image processing constants
IMAGE_SIZE = (512, 512)

# HSV color range for detecting green vegetation
# These values are optimized for satellite and aerial imagery
GREEN_LOWER = np.array([50, 40, 40])   # Lower HSV bound for green
GREEN_UPPER = np.array([120, 255, 255])  # Upper HSV bound for green


def _load_rgb_image(image_path):
    """
    Load image and convert to RGB format, resizing to standard dimensions.
    
    Args:
        image_path (str): Path to the image file
    
    Returns:
        PIL.Image: RGB image object
    """
    image = Image.open(image_path).convert("RGB")
    if image.size != IMAGE_SIZE:
        image = image.resize(IMAGE_SIZE)
    return image


def _vegetation_mask(image_path):
    """
    Generate binary vegetation mask using HSV color space analysis.
    
    Methodology:
    - Convert RGB to HSV color space (more suitable for vegetation detection)
    - Apply green color range thresholding
    - Generate binary mask (vegetation=True, non-vegetation=False)
    
    Args:
        image_path (str): Path to the satellite image
    
    Returns:
        np.ndarray: Binary mask where True indicates vegetation
    """
    rgb_image = _load_rgb_image(image_path)
    
    # Convert to HSV - a more suitable color space for vegetation detection
    # HSV separates color (Hue) from brightness, making it more robust
    hsv_image = rgb_image.convert("HSV")
    hsv_array = np.array(hsv_image)
    
    # Apply HSV range masking to identify green vegetation
    lower = GREEN_LOWER
    upper = GREEN_UPPER
    
    # Create binary mask: True where pixels fall within green range
    vegetation_mask = np.all((hsv_array >= lower) & (hsv_array <= upper), axis=2)
    
    return vegetation_mask


def _summarize_change(before_mask, after_mask):
    """
    Calculate forest change statistics from vegetation masks.
    
    Args:
        before_mask (np.ndarray): Binary vegetation mask from before image
        after_mask (np.ndarray): Binary vegetation mask from after image
    
    Returns:
        dict: Dictionary containing:
            - before_percentage: Forest coverage in before image (0-100)
            - after_percentage: Forest coverage in after image (0-100)
            - change_percentage: Percentage point change
            - result: Classification (AFFORESTATION/DEFORESTATION/NO CHANGE)
    """
    total_pixels = before_mask.size
    forest_before = int(np.sum(before_mask))
    forest_after = int(np.sum(after_mask))

    # Calculate percentages (0-100 scale)
    percent_before = (forest_before / total_pixels) * 100
    percent_after = (forest_after / total_pixels) * 100
    change = percent_after - percent_before

    # Classify change type
    if change > 0.5:  # Small threshold to filter noise
        result = "AFFORESTATION 🌱"
    elif change < -0.5:
        result = "DEFORESTATION 🌳➡️❌"
    else:
        result = "NO SIGNIFICANT CHANGE"

    return {
        "before_percentage": round(percent_before, 2),
        "after_percentage": round(percent_after, 2),
        "change_percentage": round(change, 2),
        "result": result,
    }


def analyze_forest_change(before_path, after_path):
    """
    Main function: Analyze forest change between two satellite images.
    
    Workflow:
    1. Load and process both images
    2. Generate vegetation masks for each
    3. Calculate coverage percentages
    4. Determine change magnitude and direction
    5. Return comprehensive analysis
    
    Args:
        before_path (str): Path to before satellite image
        after_path (str): Path to after satellite image
    
    Returns:
        dict: Analysis results including:
            - before_percentage: Initial forest coverage
            - after_percentage: Final forest coverage
            - change_percentage: Change magnitude
            - result: Classification of change
            - before_image: Filename of before image
            - after_image: Filename of after image
    
    Example:
        >>> result = analyze_forest_change('2014.png', '2024.png')
        >>> print(f"Change: {result['change_percentage']}%")
    """
    # Generate vegetation masks for both images
    before_mask = _vegetation_mask(before_path)
    after_mask = _vegetation_mask(after_path)
    
    # Calculate change statistics
    summary = _summarize_change(before_mask, after_mask)
    
    # Add filenames to result
    summary["before_image"] = Path(before_path).name
    summary["after_image"] = Path(after_path).name
    
    return summary


def analyze_single_image_ml(image_path):
    """
    Analyze single satellite image for vegetation coverage and forest density.
    
    Methodology:
    - Load satellite image
    - Generate vegetation mask using HSV analysis
    - Calculate forest percentage
    - Classify forest density level
    
    Args:
        image_path (str): Path to satellite image
    
    Returns:
        dict: Analysis results including:
            - image: Filename
            - forest_percentage: Vegetation coverage (0-100)
            - label: Classification (Dense/Partial/Low)
    
    Example:
        >>> result = analyze_single_image_ml('satellite.png')
        >>> print(f"Forest: {result['forest_percentage']}%")
    
    Classification Thresholds:
    - >= 50%: Dense forest cover
    - 20-49%: Partial vegetation cover
    - < 20%: Low vegetation / Urban / Barren
    """
    # Generate vegetation mask
    vegetation_mask = _vegetation_mask(image_path)
    
    # Calculate forest coverage percentage
    forest_pixels = int(np.sum(vegetation_mask))
    total_pixels = vegetation_mask.size
    forest_percentage = (forest_pixels / total_pixels) * 100

    # Classify forest density
    if forest_percentage >= 50:
        label = "FOREST COVER DETECTED ✅"
    elif forest_percentage >= 20:
        label = "PARTIAL VEGETATION COVER ⚠️"
    else:
        label = "LOW VEGETATION COVER ❌"

    return {
        "image": Path(image_path).name,
        "forest_percentage": round(forest_percentage, 2),
        "label": label,
    }

