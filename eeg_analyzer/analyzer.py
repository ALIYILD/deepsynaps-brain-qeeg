"""
EEG File Analyzer

This module contains the core analysis functionality for EEG files.
"""

import os
import warnings
from typing import Dict, List, Optional, Tuple, Union

import mne
import numpy as np
import pandas as pd
from scipy import signal, stats
from scipy.fft import fft, fftfreq


class EEGAnalyzer:
    """
    A comprehensive EEG file analyzer that processes EEG data and extracts
    various features and statistics.
    
    Parameters
    ----------
    file_path : str
        Path to the EEG file (supports .edf, .fif, .set, .vhdr, etc.)
    preload : bool, optional
        Whether to preload data into memory (default: True)
    """
    
    def __init__(self, file_path: str, preload: bool = True):
        """Initialize the EEG analyzer with a file path."""
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")
        
        self.file_path = file_path
        self.preload = preload
        self.raw = None
        self.analysis_results = {}
        
        # Load the EEG file
        self._load_file()
    
    def _load_file(self):
        """Load EEG file based on its extension."""
        file_ext = os.path.splitext(self.file_path)[1].lower()
        
        try:
            if file_ext == '.edf':
                self.raw = mne.io.read_raw_edf(self.file_path, preload=self.preload)
            elif file_ext == '.fif':
                self.raw = mne.io.read_raw_fif(self.file_path, preload=self.preload)
            elif file_ext == '.set':
                self.raw = mne.io.read_raw_eeglab(self.file_path, preload=self.preload)
            elif file_ext == '.vhdr':
                self.raw = mne.io.read_raw_brainvision(self.file_path, preload=self.preload)
            elif file_ext == '.bdf':
                self.raw = mne.io.read_raw_bdf(self.file_path, preload=self.preload)
            else:
                # Try to infer the format automatically
                warnings.warn(f"Unknown file extension {file_ext}. Attempting auto-detection...")
                self.raw = mne.io.read_raw(self.file_path, preload=self.preload)
            
            print(f"Successfully loaded: {self.file_path}")
        except Exception as e:
            raise RuntimeError(f"Failed to load EEG file: {str(e)}")
    
    def get_basic_info(self) -> Dict:
        """
        Extract basic information about the EEG recording.
        
        Returns
        -------
        dict
            Basic information including channels, sampling rate, duration, etc.
        """
        info = {
            'file_path': self.file_path,
            'file_name': os.path.basename(self.file_path),
            'n_channels': len(self.raw.ch_names),
            'channel_names': self.raw.ch_names,
            'sampling_rate': self.raw.info['sfreq'],
            'duration_seconds': self.raw.times[-1],
            'n_samples': len(self.raw.times),
            'channel_types': dict(zip(
                self.raw.ch_names, 
                self.raw.get_channel_types()
            )),
            'highpass': self.raw.info['highpass'],
            'lowpass': self.raw.info['lowpass'],
            'measurement_date': self.raw.info['meas_date'],
        }
        
        self.analysis_results['basic_info'] = info
        return info
    
    def analyze_channel_statistics(self) -> pd.DataFrame:
        """
        Compute statistical measures for each channel.
        
        Returns
        -------
        pd.DataFrame
            DataFrame containing statistics for each channel
        """
        data = self.raw.get_data()
        channel_names = self.raw.ch_names
        
        stats_list = []
        for i, ch_name in enumerate(channel_names):
            ch_data = data[i, :]
            
            ch_stats = {
                'channel': ch_name,
                'mean': np.mean(ch_data),
                'std': np.std(ch_data),
                'variance': np.var(ch_data),
                'min': np.min(ch_data),
                'max': np.max(ch_data),
                'median': np.median(ch_data),
                'range': np.ptp(ch_data),
                'skewness': stats.skew(ch_data),
                'kurtosis': stats.kurtosis(ch_data),
                'rms': np.sqrt(np.mean(ch_data**2)),
                'zero_crossings': np.sum(np.diff(np.sign(ch_data)) != 0),
            }
            stats_list.append(ch_stats)
        
        df = pd.DataFrame(stats_list)
        self.analysis_results['channel_statistics'] = df
        return df
    
    def analyze_frequency_bands(self) -> pd.DataFrame:
        """
        Analyze power in different frequency bands (Delta, Theta, Alpha, Beta, Gamma).
        
        Returns
        -------
        pd.DataFrame
            DataFrame containing power in each frequency band for each channel
        """
        # Define frequency bands
        bands = {
            'Delta': (0.5, 4),
            'Theta': (4, 8),
            'Alpha': (8, 13),
            'Beta': (13, 30),
            'Gamma': (30, 50),
        }
        
        data = self.raw.get_data()
        sfreq = self.raw.info['sfreq']
        channel_names = self.raw.ch_names
        
        band_powers = []
        
        for i, ch_name in enumerate(channel_names):
            ch_data = data[i, :]
            
            # Compute power spectral density using Welch's method
            freqs, psd = signal.welch(ch_data, fs=sfreq, nperseg=min(len(ch_data), 2048))
            
            ch_band_power = {'channel': ch_name}
            
            for band_name, (low, high) in bands.items():
                # Find indices of frequencies in the band
                idx = np.logical_and(freqs >= low, freqs <= high)
                # Compute mean power in the band
                band_power = np.mean(psd[idx])
                ch_band_power[f'{band_name}_power'] = band_power
                ch_band_power[f'{band_name}_relative'] = band_power / np.sum(psd)
            
            band_powers.append(ch_band_power)
        
        df = pd.DataFrame(band_powers)
        self.analysis_results['frequency_bands'] = df
        return df
    
    def detect_artifacts(self) -> Dict:
        """
        Detect potential artifacts in the EEG data.
        
        Returns
        -------
        dict
            Dictionary containing artifact detection results
        """
        data = self.raw.get_data()
        sfreq = self.raw.info['sfreq']
        
        artifacts = {
            'high_amplitude_channels': [],
            'flat_channels': [],
            'high_frequency_noise': [],
        }
        
        # Threshold for high amplitude (in microvolts if data is in Volts)
        high_amp_threshold = 5 * np.median(np.std(data, axis=1))
        flat_threshold = 1e-10
        
        for i, ch_name in enumerate(self.raw.ch_names):
            ch_data = data[i, :]
            
            # Check for high amplitude
            if np.std(ch_data) > high_amp_threshold:
                artifacts['high_amplitude_channels'].append({
                    'channel': ch_name,
                    'std': np.std(ch_data),
                    'max_amplitude': np.max(np.abs(ch_data))
                })
            
            # Check for flat channels
            if np.std(ch_data) < flat_threshold:
                artifacts['flat_channels'].append({
                    'channel': ch_name,
                    'std': np.std(ch_data)
                })
            
            # Check for high-frequency noise
            freqs, psd = signal.welch(ch_data, fs=sfreq, nperseg=min(len(ch_data), 2048))
            high_freq_idx = freqs > 50
            if np.mean(psd[high_freq_idx]) > 2 * np.median(psd):
                artifacts['high_frequency_noise'].append({
                    'channel': ch_name,
                    'high_freq_power': np.mean(psd[high_freq_idx])
                })
        
        self.analysis_results['artifacts'] = artifacts
        return artifacts
    
    def analyze_signal_quality(self) -> Dict:
        """
        Assess overall signal quality metrics.
        
        Returns
        -------
        dict
            Dictionary containing signal quality metrics
        """
        data = self.raw.get_data()
        
        quality_metrics = {
            'overall_snr': self._calculate_snr(data),
            'data_completeness': 1.0 - (np.sum(np.isnan(data)) / data.size),
            'n_channels_analyzed': len(self.raw.ch_names),
            'n_channels_good': 0,
            'n_channels_bad': 0,
        }
        
        # Simple heuristic for good/bad channels
        std_values = np.std(data, axis=1)
        median_std = np.median(std_values)
        
        for std_val in std_values:
            if 0.1 * median_std < std_val < 10 * median_std:
                quality_metrics['n_channels_good'] += 1
            else:
                quality_metrics['n_channels_bad'] += 1
        
        quality_metrics['channel_quality_ratio'] = (
            quality_metrics['n_channels_good'] / quality_metrics['n_channels_analyzed']
        )
        
        self.analysis_results['signal_quality'] = quality_metrics
        return quality_metrics
    
    def _calculate_snr(self, data: np.ndarray) -> float:
        """
        Calculate signal-to-noise ratio.
        
        Parameters
        ----------
        data : np.ndarray
            EEG data array
            
        Returns
        -------
        float
            SNR value in dB
        """
        signal_power = np.mean(data**2)
        # Estimate noise as high-frequency component
        noise_estimate = np.mean(np.diff(data, axis=1)**2)
        
        if noise_estimate > 0:
            snr = 10 * np.log10(signal_power / noise_estimate)
        else:
            snr = np.inf
        
        return snr
    
    def run_full_analysis(self) -> Dict:
        """
        Run all analysis methods and compile results.
        
        Returns
        -------
        dict
            Complete analysis results
        """
        print("Running comprehensive EEG analysis...")
        
        print("  - Extracting basic information...")
        self.get_basic_info()
        
        print("  - Computing channel statistics...")
        self.analyze_channel_statistics()
        
        print("  - Analyzing frequency bands...")
        self.analyze_frequency_bands()
        
        print("  - Detecting artifacts...")
        self.detect_artifacts()
        
        print("  - Assessing signal quality...")
        self.analyze_signal_quality()
        
        print("Analysis complete!")
        
        return self.analysis_results
