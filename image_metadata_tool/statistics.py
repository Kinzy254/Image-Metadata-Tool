"""
Higher-Order Statistical Tensor Extraction Framework.
Computes higher-order moments (Skewness, Kurtosis) alongside multi-point percentiles.
"""
import numpy as np
import cv2
from scipy.stats import skew, kurtosis
from image_metadata_tool.models import StatisticalMetadata

class StatisticalAnalyzer:
    @staticmethod
    def analyze(matrix: np.ndarray) -> StatisticalMetadata:
        """
        Flattens the image array to calculate statistical distributions and variance.
        """
        if len(matrix.shape) == 3:
            flat = cv2.cvtColor(matrix, cv2.COLOR_BGR2GRAY).flatten()
        else:
            flat = matrix.flatten()

        mean_val = float(np.mean(flat))
        median_val = float(np.median(flat))
        variance_val = float(np.var(flat))
        std_val = float(np.std(flat))

        # Direct computation of statistical moment metrics
        skew_val = float(skew(flat)) if std_val > 0 else 0.0
        kurt_val = float(kurtosis(flat)) if std_val > 0 else 0.0

        # Extract continuous multi-point distributions
        p_points = [10, 25, 50, 75, 90, 99]
        percentile_vals = np.percentile(flat, p_points)
        percentiles_dict = {f"p{p}": float(v) for p, v in zip(p_points, percentile_vals)}

        return StatisticalMetadata(
            mean=mean_val,
            median=median_val,
            variance=variance_val,
            standard_deviation=std_val,
            skewness=skew_val,
            kurtosis=kurt_val,
            percentiles=percentiles_dict
        )