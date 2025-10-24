"""
Quick Demo: EEG Analyzer with Sample Data

This creates a sample EEG file and runs the complete analysis.
"""

import os
import tempfile
import mne
import numpy as np
from eeg_analyzer import EEGAnalyzer, ReportGenerator


def create_sample_eeg_file(filename='sample_eeg.fif'):
    """Create a sample EEG file for demonstration."""
    print("Creating sample EEG data...")
    
    # Parameters
    n_channels = 10
    n_times = 10000  # 10 seconds at 1000 Hz
    sfreq = 1000  # Sampling frequency
    
    # Create channel names (standard 10-20 system)
    ch_names = ['Fp1', 'Fp2', 'F3', 'F4', 'C3', 'C4', 'P3', 'P4', 'O1', 'O2']
    
    # Create MNE info structure
    info = mne.create_info(
        ch_names=ch_names,
        ch_types=['eeg'] * n_channels,
        sfreq=sfreq
    )
    
    # Generate realistic EEG-like data
    # Mix of different frequency components
    t = np.arange(n_times) / sfreq
    data = np.zeros((n_channels, n_times))
    
    for i in range(n_channels):
        # Add different frequency components
        # Alpha rhythm (8-13 Hz)
        data[i] += 50e-6 * np.sin(2 * np.pi * 10 * t)
        # Beta rhythm (13-30 Hz)
        data[i] += 30e-6 * np.sin(2 * np.pi * 20 * t)
        # Add some noise
        data[i] += 10e-6 * np.random.randn(n_times)
        # Add slight channel-specific variation
        data[i] += i * 5e-6 * np.sin(2 * np.pi * 5 * t)
    
    # Create Raw object
    raw = mne.io.RawArray(data, info, verbose=False)
    
    # Save to file
    raw.save(filename, overwrite=True, verbose=False)
    print(f"✓ Sample EEG file created: {filename}")
    
    return filename


def main():
    """Main demo function."""
    print("=" * 80)
    print("EEG ANALYZER - DEMONSTRATION")
    print("=" * 80)
    print()
    
    # Step 1: Create sample EEG file
    print("STEP 1: Creating Sample EEG Data")
    print("-" * 80)
    sample_file = create_sample_eeg_file('demo_sample_eeg_raw.fif')
    print()
    
    # Step 2: Initialize analyzer
    print("STEP 2: Loading and Analyzing EEG File")
    print("-" * 80)
    analyzer = EEGAnalyzer(sample_file)
    print()
    
    # Step 3: Run analysis
    print("STEP 3: Running Comprehensive Analysis")
    print("-" * 80)
    results = analyzer.run_full_analysis()
    print()
    
    # Step 4: Display key results
    print("STEP 4: Key Analysis Results")
    print("-" * 80)
    
    # Basic info
    info = results['basic_info']
    print(f"📊 Recording Information:")
    print(f"   Channels: {info['n_channels']}")
    print(f"   Sampling Rate: {info['sampling_rate']} Hz")
    print(f"   Duration: {info['duration_seconds']:.2f} seconds")
    print()
    
    # Signal quality
    quality = results['signal_quality']
    print(f"✅ Signal Quality:")
    print(f"   SNR: {quality['overall_snr']:.2f} dB")
    print(f"   Good Channels: {quality['n_channels_good']}/{quality['n_channels_analyzed']}")
    print(f"   Quality Ratio: {quality['channel_quality_ratio']*100:.1f}%")
    print()
    
    # Artifacts
    artifacts = results['artifacts']
    print(f"⚠️  Artifact Detection:")
    print(f"   High Amplitude Channels: {len(artifacts['high_amplitude_channels'])}")
    print(f"   Flat Channels: {len(artifacts['flat_channels'])}")
    print(f"   Noisy Channels: {len(artifacts['high_frequency_noise'])}")
    print()
    
    # Frequency bands (show average across channels)
    freq_df = results['frequency_bands']
    print(f"🌊 Frequency Band Analysis (Average Power):")
    for band in ['Delta', 'Theta', 'Alpha', 'Beta', 'Gamma']:
        power_col = f'{band}_power'
        if power_col in freq_df.columns:
            avg_power = freq_df[power_col].mean()
            print(f"   {band:8s}: {avg_power:.2e}")
    print()
    
    # Step 5: Generate reports
    print("STEP 5: Generating Reports")
    print("-" * 80)
    report_gen = ReportGenerator(results, output_dir='./demo_reports')
    outputs = report_gen.generate_full_report()
    print()
    
    # Step 6: Summary
    print("=" * 80)
    print("✅ DEMONSTRATION COMPLETE!")
    print("=" * 80)
    print()
    print("📁 Generated Files:")
    print(f"   Sample EEG: {sample_file}")
    print(f"   Text Report: demo_reports/eeg_analysis_report.txt")
    print(f"   HTML Report: demo_reports/eeg_analysis_report.html")
    print(f"   Visualizations: demo_reports/*.png")
    print()
    print("💡 Next Steps:")
    print("   1. Open demo_reports/eeg_analysis_report.html in your browser")
    print("   2. Try with your own EEG file:")
    print("      python analyze_eeg.py your_file.edf")
    print("   3. Read QUICKSTART.md for more information")
    print()
    print("=" * 80)


if __name__ == '__main__':
    main()
