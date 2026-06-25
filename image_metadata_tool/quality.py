"""
Digital Signal and Structural Quality Measurement Pipeline.
Applies mathematical proofs (Laplacian Variance, Gradients, Noise Estimation via Img-Diff)
to calculate image clarity and artifacts without reference datasets.
"""
import cv2
import numpy as np
from image_metadata_tool.models import QualityMetrics

class QualityAnalyzer:
    @staticmethod
    def analyze(matrix: np.ndarray) -> QualityMetrics:
        """
        Runs mathematical analysis on pixel arrays to score clarity and artifacts.
        """
        if len(matrix.shape) == 3:
            gray = cv2.cvtColor(matrix, cv2.COLOR_BGR2GRAY)
        else:
            gray = matrix.copy()

        # Brightness, Contrast and Base Properties
        brightness = float(np.mean(gray))
        contrast = float(np.std(gray))

        # Sharpness Tracking Matrix Layer via Discrete Laplacian Operator Variance
        laplacian_var = cv2.Laplacian(gray, cv2.CV_64F).var()
        sharpness = float(laplacian_var)
        blur_score = 1.0 / (sharpness + 0.0001)

        # Noise Estimation via Fast Wavelet/Im-diff Filtering Approximation Matrix
        # Computes standard deviation of high frequency residual noise patterns
        kernel = np.array([[1, -2, 1], [-2, 4, -2], [1, -2, 1]], dtype=np.float32)
        noise_sigma = np.sum(np.abs(cv2.filter2D(gray, -1, kernel)))
        noise_sigma = float(noise_sigma * np.sqrt(0.5 * np.pi) / (6 * (gray.shape[0] - 2) * (gray.shape[1] - 2)))

        # Dynamic Range DB Modeling
        min_val, max_val, _, _ = cv2.minMaxLoc(gray)
        dynamic_range = 20 * np.log10((max_val + 1.0) / (min_val + 1.0))

        # Shannon Spatial Spatial Intensity Entropy Engine
        hist = cv2.calcHist([gray], [0], None, [256], [0, 256])
        hist_norm = hist / hist.sum()
        hist_norm = hist_norm[hist_norm > 0]
        entropy = float(-np.sum(hist_norm * np.log2(hist_norm)))

        # Edge Density Metric Layer
        edges = cv2.Canny(gray, 50, 150)
        edge_density = float(np.sum(edges > 0) / edges.size)

        # Sobel Field Structural Gradient Strengths
        sobel_x = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
        sobel_y = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)
        grad_mag = cv2.magnitude(sobel_x, sobel_y)
        mean_grad = float(np.mean(grad_mag))

        # Signal-to-Noise Ratio Estimation Profile
        snr_db = 20 * np.log10(brightness / (noise_sigma + 0.0001)) if noise_sigma > 0 else 60.0

        return QualityMetrics(
            brightness=brightness,
            contrast=contrast,
            sharpness_laplacian=sharpness,
            blur_score=blur_score,
            noise_estimate_sigma=noise_sigma,
            dynamic_range_db=float(dynamic_range),
            entropy=entropy,
            edge_density=edge_density,
            gradient_magnitude_mean=mean_grad,
            snr_db=float(snr_db)
        )