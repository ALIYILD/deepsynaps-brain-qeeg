"""
Main script to analyze EEG files and generate reports.

Usage:
    python analyze_eeg.py <path_to_eeg_file> [--output_dir <directory>]

Example:
    python analyze_eeg.py data/sample.edf
    python analyze_eeg.py data/sample.edf --output_dir ./my_reports
"""

import argparse
import os
import sys

from eeg_analyzer import EEGAnalyzer, ReportGenerator


def main():
    """Main function to run EEG analysis."""
    # Parse command line arguments
    parser = argparse.ArgumentParser(
        description='Analyze EEG files and generate comprehensive reports'
    )
    parser.add_argument(
        'eeg_file',
        type=str,
        help='Path to the EEG file (supports .edf, .fif, .set, .vhdr, .bdf, etc.)'
    )
    parser.add_argument(
        '--output_dir',
        type=str,
        default='./eeg_reports',
        help='Directory to save analysis reports (default: ./eeg_reports)'
    )
    parser.add_argument(
        '--no-plots',
        action='store_true',
        help='Skip generating visualization plots'
    )
    
    args = parser.parse_args()
    
    # Check if file exists
    if not os.path.exists(args.eeg_file):
        print(f"Error: File not found: {args.eeg_file}")
        sys.exit(1)
    
    print("=" * 80)
    print("EEG FILE ANALYZER")
    print("=" * 80)
    print(f"Input file: {args.eeg_file}")
    print(f"Output directory: {args.output_dir}")
    print("=" * 80)
    print()
    
    try:
        # Step 1: Initialize analyzer and load file
        print("Step 1: Loading EEG file...")
        analyzer = EEGAnalyzer(args.eeg_file, preload=True)
        print("✓ File loaded successfully\n")
        
        # Step 2: Run comprehensive analysis
        print("Step 2: Running comprehensive analysis...")
        results = analyzer.run_full_analysis()
        print("✓ Analysis complete\n")
        
        # Step 3: Generate reports
        print("Step 3: Generating reports...")
        report_gen = ReportGenerator(results, output_dir=args.output_dir)
        
        # Generate text report
        text_report = report_gen.generate_text_report()
        print(f"✓ Text report: {text_report}")
        
        # Generate HTML report
        html_report = report_gen.generate_html_report()
        print(f"✓ HTML report: {html_report}")
        
        # Generate visualizations
        if not args.no_plots:
            print("\nStep 4: Generating visualizations...")
            plots = report_gen.generate_visualizations()
            for plot in plots:
                print(f"✓ Plot: {plot}")
        
        print("\n" + "=" * 80)
        print("ANALYSIS COMPLETE!")
        print("=" * 80)
        print(f"\nAll outputs saved to: {args.output_dir}")
        print("\nYou can now:")
        print(f"  1. View the text report: {text_report}")
        print(f"  2. Open the HTML report in a browser: {html_report}")
        if not args.no_plots:
            print(f"  3. Check the visualization plots in: {args.output_dir}")
        print()
        
    except Exception as e:
        print(f"\n❌ Error during analysis: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == '__main__':
    main()
