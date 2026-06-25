"""
Colorimetric Tensor Transformation Framework.
Applies vector operations for color metrics, including K-Means clustering and Shannon Color Entropy.
"""
import cv2
import numpy as np
from typing import List
from image_metadata_tool.models import ColorMetadata
from image_metadata_tool.config import KMEANS_DOMINANT_COLORS_COUNT

class ColorAnalyzer:
    @staticmethod
    def analyze(matrix: np.ndarray, has_alpha: bool) -> ColorMetadata:
        """
        Performs optimized tensor transformations across RGB, HSV, and LAB spaces.
        """
        # Standardize matrix slice explicitly to 3 channels to omit alpha bias
        if has_alpha and matrix.shape[2] == 4:
            bgr = cv2.cvtColor(matrix, cv2.COLOR_BGRA2BGR)
        elif len(matrix.shape) == 2:
            bgr = cv2.cvtColor(matrix, cv2.COLOR_GRAY2BGR)
        else:
            bgr = matrix.copy()

        rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
        hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)
        lab = cv2.cvtColor(bgr, cv2.COLOR_BGR2LAB)

        # Vectorized Statistical Computations
        avg_rgb = np.mean(rgb, axis=(0, 1)).tolist()
        avg_hsv = np.mean(hsv, axis=(0, 1)).tolist()
        avg_lab = np.mean(lab, axis=(0, 1)).tolist()

        median_color = np.median(rgb, axis=(0, 1)).astype(int).tolist()
        min_color = np.min(rgb, axis=(0, 1)).astype(int).tolist()
        max_color = np.max(rgb, axis=(0, 1)).astype(int).tolist()
        var_color = np.var(rgb, axis=(0, 1)).tolist()

        # Dominant Color Core Engine via Vectorized K-Means
        pixels = rgb.reshape(-1, 3).astype(np.float32)
        criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 10, 1.0)
        flags = cv2.KMEANS_RANDOM_CENTERS
        
        try:
            _, labels, centers = cv2.kmeans(pixels, KMEANS_DOMINANT_COLORS_COUNT, None, criteria, 10, flags)
            dominant_colors = centers.astype(int).tolist()
        except Exception:
            dominant_colors = [median_color] * KMEANS_DOMINANT_COLORS_COUNT

        # Hasler and Suesstrunk Colorfulness Scoring Vector Formula
        rg = np.absolute(rgb[:, :, 0].astype(np.float32) - rgb[:, :, 1].astype(np.float32))
        yb = np.absolute(0.5 * (rgb[:, :, 0].astype(np.float32) + rgb[:, :, 1].astype(np.float32)) - rgb[:, :, 2].astype(np.float32))
        std_rg, std_yb = np.std(rg), np.std(yb)
        mean_rg, mean_yb = np.mean(rg), np.mean(yb)
        colorfulness = np.sqrt(std_rg**2 + std_yb**2) + 0.3 * np.sqrt(mean_rg**2 + mean_yb**2)

        # Shannon Color Space Information Entropy Evaluation
        hist, _ = np.histogramdd(pixels, bins=(8, 8, 8), range=((0, 256), (0, 256), (0, 256)))
        hist_prob = hist / np.sum(hist)
        hist_prob = hist_prob[hist_prob > 0]
        color_entropy = float(-np.sum(hist_prob * np.log2(hist_prob)))

        return ColorMetadata(
            average_rgb=avg_rgb,
            average_hsv=avg_hsv,
            average_lab=avg_lab,
            median_color=median_color,
            min_color=min_color,
            max_color=max_color,
            dominant_colors_kmeans=dominant_colors,
            colorfulness_metric=float(colorfulness),
            color_entropy=color_entropy,
            color_variance=var_color
        )