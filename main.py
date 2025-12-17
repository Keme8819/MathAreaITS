"""
Main entry point for Math Area ITS
Run this file to start the application
"""

import sys
import os
from tkinter import messagebox
import tkinter as tk

# Import our modules
from ontology_manager import OntologyManager
from gui_interface import AreaCalculatorGUI

def main():
    """Main function to start the application"""
    
    print("=" * 60)
    print("Math Area Calculator - Intelligent Tutoring System")
    print("=" * 60)
    
    # Path to ontology file
    # IMPORTANT: Change this path to where you saved your MathAreaITS.owl file
    ontology_path = "MathAreaITS.owl"  # Change this if your file is elsewhere
    
    # Alternative: Use absolute path
    # ontology_path = r"C:\Users\YourName\Desktop\MathAreaITS.owl"
    
    print(f"\nLooking for ontology file: {ontology_path}")
    
    # Check if file exists
    if not os.path.exists(ontology_path):
        print(f"\n✗ ERROR: Ontology file not found at: {ontology_path}")
        print("\nPlease ensure:")
        print("1. You have created the MathAreaITS.owl file in Protégé")
        print("2. The file is in the same directory as this script")
        print("3. Or update the 'ontology_path' variable in main.py with the correct path")
        
        # Show GUI error message
        root = tk.Tk()
        root.withdraw()
        messagebox.showerror(
            "Ontology File Not Found",
            f"Could not find MathAreaITS.owl at:\n{os.path.abspath(ontology_path)}\n\n"
            "Please ensure the ontology file is in the correct location."
        )
        root.destroy()
        sys.exit(1)
    
    try:
        # Initialize ontology manager
        print("\nInitializing ontology manager...")
        onto_manager = OntologyManager(ontology_path)
        
        # Check if ontology loaded successfully
        if onto_manager.onto is None:
            print("\n✗ ERROR: Failed to load ontology")
            sys.exit(1)
        
        print("✓ Ontology loaded successfully!")
        
        # Get available shapes
        shapes = onto_manager.get_all_shapes()
        print(f"✓ Available shapes: {', '.join(shapes)}")
        
        # Create and run GUI
        print("\nStarting GUI...")
        app = AreaCalculatorGUI(onto_manager)
        print("✓ GUI initialized successfully!")
        print("\n" + "=" * 60)
        print("Application is running. Close the window to exit.")
        print("=" * 60 + "\n")
        
        app.run()
        
    except Exception as e:
        print(f"\n✗ ERROR: {e}")
        print("\nPlease check:")
        print("1. The ontology file is valid")
        print("2. All required libraries are installed (owlready2)")
        print("3. The file path is correct")
        
        # Show GUI error message
        root = tk.Tk()
        root.withdraw()
        messagebox.showerror(
            "Application Error",
            f"An error occurred:\n{str(e)}\n\n"
            "Please check the console for more details."
        )
        root.destroy()
        sys.exit(1)

if __name__ == "__main__":
    main()