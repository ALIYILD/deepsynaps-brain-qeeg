"""
Example: EEG File Analysis and Report Generation

This example demonstrates how to use the EEG Analyzer to analyze
EEG files and generate comprehensive reports.

You can use this with any EEG file supported by MNE-Python or with
Braindecode datasets.
"""

import os
import sys

# Add parent directory to path to import eeg_analyzer
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from eeg_analyzer import EEGAnalyzer, ReportGenerator


# Example 1: Analyze a local EEG file
def example_1_local_file():
    """
    Example 1: Analyze a local EEG file
    
    Replace 'path/to/your/file.edf' with an actual EEG file path
    """
    print("=" * 80)
    print("EXAMPLE 1: Analyze a Local EEG File")
    print("=" * 80)
    
    # Path to your EEG file
    eeg_file = 'path/to/your/file.edf'  # Change this to your file
    
    # Check if file exists
    if not os.path.exists(eeg_file):
        print(f"File not found: {eeg_file}")
        print("Please update the path to point to an actual EEG file.")
        return
    
    # Initialize analyzer
    print(f"\nLoading EEG file: {eeg_file}")
    analyzer = EEGAnalyzer(eeg_file)
    
    # Run full analysis
    print("\nRunning comprehensive analysis...")
    results = analyzer.run_full_analysis()
    
    # Generate reports
    print("\nGenerating reports...")
    report_gen = ReportGenerator(results, output_dir='./example_reports')
    outputs = report_gen.generate_full_report()
    
    print(f"\n✓ Reports generated in: ./example_reports")


# Example 2: Step-by-step analysis
def example_2_step_by_step():
    """
    Example 2: Perform step-by-step analysis
    
    This shows how to access individual analysis components
    """
    print("\n" + "=" * 80)
    print("EXAMPLE 2: Step-by-Step Analysis")
    print("=" * 80)
    
    eeg_file = 'path/to/your/file.edf'  # Change this to your file
    
    if not os.path.exists(eeg_file):
        print(f"File not found: {eeg_file}")
        print("Please update the path to point to an actual EEG file.")
        return
    
    # Initialize analyzer
    analyzer = EEGAnalyzer(eeg_file)
    
    # Step 1: Get basic information
    print("\n--- Basic Information ---")
    basic_info = analyzer.get_basic_info()
    print(f"Channels: {basic_info['n_channels']}")
    print(f"Sampling Rate: {basic_info['sampling_rate']} Hz")
    print(f"Duration: {basic_info['duration_seconds']:.2f} seconds")
    
    # Step 2: Analyze channel statistics
    print("\n--- Channel Statistics ---")
    stats_df = analyzer.analyze_channel_statistics()
    print(f"Computed statistics for {len(stats_df)} channels")
    print("\nFirst 5 channels:")
    print(stats_df.head())
    
    # Step 3: Analyze frequency bands
    print("\n--- Frequency Band Analysis ---")
    freq_df = analyzer.analyze_frequency_bands()
    print(f"Analyzed frequency bands for {len(freq_df)} channels")
    print("\nFirst 5 channels:")
    print(freq_df.head())
    
    # Step 4: Detect artifacts
    print("\n--- Artifact Detection ---")
    artifacts = analyzer.detect_artifacts()
    print(f"High amplitude channels: {len(artifacts['high_amplitude_channels'])}")
    print(f"Flat channels: {len(artifacts['flat_channels'])}")
    print(f"High-frequency noise: {len(artifacts['high_frequency_noise'])}")
    
    # Step 5: Assess signal quality
    print("\n--- Signal Quality ---")
    quality = analyzer.analyze_signal_quality()
    print(f"Overall SNR: {quality['overall_snr']:.2f} dB")
    print(f"Good channels: {quality['n_channels_good']} / {quality['n_channels_analyzed']}")
    print(f"Quality ratio: {quality['channel_quality_ratio'] * 100:.2f}%")


# Example 3: Using with Braindecode datasets
def example_3_braindecode_integration():
    """
    Example 3: Integration with Braindecode datasets
    
    This shows how to use the analyzer with Braindecode datasets
    """
    print("\n" + "=" * 80)
    print("EXAMPLE 3: Braindecode Integration")
    print("=" * 80)
    
    try:
        from braindecode.datasets import MOABBDataset
        import tempfile
        
        # Load a small dataset
        print("\nLoading Braindecode dataset...")
        dataset = MOABBDataset(dataset_name="BNCI2014001", subject_ids=[1])
        
        # Get the raw object from first dataset
        # Type: ignore is used because we know the dataset has a raw attribute
        raw = dataset.datasets[0].raw  # type: ignore
        
        # Save to temporary file (required for the analyzer)
        with tempfile.NamedTemporaryFile(suffix='.fif', delete=False) as tmp:
            tmp_path = tmp.name
            raw.save(tmp_path, overwrite=True)
        
        # Analyze the file
        print(f"\nAnalyzing dataset...")
        analyzer = EEGAnalyzer(tmp_path)
        
        # Get basic info
        info = analyzer.get_basic_info()
        print(f"\nDataset info:")
        print(f"  Channels: {info['n_channels']}")
        print(f"  Sampling rate: {info['sampling_rate']} Hz")
        print(f"  Duration: {info['duration_seconds']:.2f} seconds")
        
        # Run analysis
        results = analyzer.run_full_analysis()
        
        # Generate report
        report_gen = ReportGenerator(results, output_dir='./braindecode_reports')
        report_gen.generate_text_report()
        
        print(f"\n✓ Analysis complete! Report in: ./braindecode_reports")
        
        # Clean up
        os.unlink(tmp_path)
        
    except ImportError:
        print("Braindecode not installed. Install with: pip install braindecode")
    except Exception as e:
        print(f"Error: {e}")


# Example 4: Batch processing multiple files
def example_4_batch_processing():
    """
    Example 4: Batch process multiple EEG files
    """
    print("\n" + "=" * 80)
    print("EXAMPLE 4: Batch Processing")
    print("=" * 80)
    
    # Directory containing EEG files
    data_dir = './eeg_data'  # Change this to your data directory
    
    if not os.path.exists(data_dir):
        print(f"Directory not found: {data_dir}")
        print("Please update the path to point to a directory with EEG files.")
        return
    
    # Find all EEG files
    eeg_files = [f for f in os.listdir(data_dir) if f.endswith(('.edf', '.fif', '.set'))]
    
    if not eeg_files:
        print(f"No EEG files found in {data_dir}")
        return
    
    print(f"\nFound {len(eeg_files)} EEG files")
    
    # Process each file
    for i, filename in enumerate(eeg_files, 1):
        print(f"\n[{i}/{len(eeg_files)}] Processing: {filename}")
        
        file_path = os.path.join(data_dir, filename)
        output_dir = os.path.join('./batch_reports', os.path.splitext(filename)[0])
        
        try:
            # Analyze
            analyzer = EEGAnalyzer(file_path)
            results = analyzer.run_full_analysis()
            
            # Generate reports
            report_gen = ReportGenerator(results, output_dir=output_dir)
            report_gen.generate_full_report()
            
            print(f"  ✓ Complete! Reports in: {output_dir}")
            
        except Exception as e:
            print(f"  ✗ Error: {e}")


# Example 5: Custom analysis
def example_5_custom_analysis():
    """
    Example 5: Perform custom analysis on EEG data
    """
    print("\n" + "=" * 80)
    print("EXAMPLE 5: Custom Analysis")
    print("=" * 80)
    
    eeg_file = 'path/to/your/file.edf'  # Change this to your file
    
    if not os.path.exists(eeg_file):
        print(f"File not found: {eeg_file}")
        print("Please update the path to point to an actual EEG file.")
        return
    
    # Initialize analyzer
    analyzer = EEGAnalyzer(eeg_file)
    
    # Access the raw MNE object for custom processing
    raw = analyzer.raw
    
    if raw is None:
        print("Error: Could not load raw data")
        return
    
    # Custom preprocessing
    print("\nApplying custom preprocessing...")
    raw.filter(l_freq=1.0, h_freq=40.0, verbose=False)
    
    # Get channel data
    data = raw.get_data()
    
    # Custom analysis: Calculate correlation between channels
    import numpy as np
    
    print("\nCalculating inter-channel correlations...")
    n_channels = data.shape[0]
    correlations = np.corrcoef(data)
    
    # Find highly correlated channel pairs
    print("\nHighly correlated channel pairs (r > 0.9):")
    for i in range(n_channels):
        for j in range(i+1, n_channels):
            if correlations[i, j] > 0.9:
                print(f"  {raw.ch_names[i]} <-> {raw.ch_names[j]}: r = {correlations[i, j]:.3f}")
    
    # You can add more custom analysis here
    print("\n✓ Custom analysis complete!")


def main():
    """
    Main function to run examples
    """
    print("\n" + "=" * 80)
    print("EEG ANALYZER - EXAMPLES")
    print("=" * 80)
    print("\nThis script contains several examples:")
    print("  1. Analyze a local EEG file")
    print("  2. Step-by-step analysis")
    print("  3. Braindecode integration")
    print("  4. Batch processing")
    print("  5. Custom analysis")
    print("\nNote: Update file paths in the examples before running!")
    print("=" * 80)
    
    # Uncomment the examples you want to run:
    
    # example_1_local_file()
    # example_2_step_by_step()
    # example_3_braindecode_integration()
    # example_4_batch_processing()
    # example_5_custom_analysis()
    
    print("\n" + "=" * 80)
    print("Uncomment the examples you want to run in the main() function!")
    print("=" * 80)


if __name__ == '__main__':
    main()
