"""
Ontology Manager for Math Area ITS
Handles loading and querying the OWL ontology
"""

from owlready2 import *
import os

class OntologyManager:
    def __init__(self, ontology_path):
        """
        Initialize the ontology manager
        
        Args:
            ontology_path (str): Path to the OWL file
        """
        self.ontology_path = ontology_path
        self.onto = None
        self.load_ontology()
    
    def load_ontology(self):
        """Load the ontology from OWL file"""
        try:
            if not os.path.exists(self.ontology_path):
                raise FileNotFoundError(f"Ontology file not found: {self.ontology_path}")
            
            self.onto = get_ontology(f"file://{os.path.abspath(self.ontology_path)}").load()
            print(f"✓ Ontology loaded successfully from {self.ontology_path}")
            return True
        except Exception as e:
            print(f"✗ Error loading ontology: {e}")
            return False
    
    def get_all_shapes(self):
        """
        Get all shape classes from the ontology
        
        Returns:
            list: List of shape class names
        """
        try:
            # Get the Shape class
            Shape = self.onto.search_one(iri="*Shape")
            if not Shape:
                return ["Triangle", "Rectangle", "Square", "Circle", "Trapezoid"]
            
            # Get all subclasses
            shapes = []
            for subclass in Shape.descendants():
                if subclass != Shape and not subclass.name.endswith("Polygon") and not subclass.name.endswith("Quadrilateral"):
                    shapes.append(subclass.name)
            
            return shapes if shapes else ["Triangle", "Rectangle", "Square", "Circle", "Trapezoid"]
        except Exception as e:
            print(f"Error getting shapes: {e}")
            return ["Triangle", "Rectangle", "Square", "Circle", "Trapezoid"]
    
    def get_shape_formula(self, shape_name):
        """
        Get the formula for a specific shape
        
        Args:
            shape_name (str): Name of the shape
            
        Returns:
            str: Formula expression or default formula
        """
        formulas = {
            "Triangle": "Area = 0.5 × base × height",
            "RightTriangle": "Area = 0.5 × base × height",
            "EquilateralTriangle": "Area = 0.5 × base × height",
            "IsoscelesTriangle": "Area = 0.5 × base × height",
            "Rectangle": "Area = length × width",
            "Square": "Area = side × side",
            "Circle": "Area = π × radius²",
            "Parallelogram": "Area = base × height",
            "Trapezoid": "Area = 0.5 × (base1 + base2) × height"
        }
        
        try:
            # Search for formula in ontology
            shape_class = self.onto.search_one(iri=f"*{shape_name}")
            if shape_class:
                # Try to find formula through hasFormula property
                if hasattr(self.onto, 'hasFormula'):
                    for individual in self.onto.individuals():
                        if hasattr(individual, 'is_a') and shape_class in individual.is_a:
                            if hasattr(individual, 'hasFormula') and individual.hasFormula:
                                formula_individual = individual.hasFormula[0]
                                if hasattr(formula_individual, 'formulaExpression'):
                                    return f"Area = {formula_individual.formulaExpression[0]}"
            
            # Return default formula
            return formulas.get(shape_name, "Formula not found")
        except Exception as e:
            print(f"Error getting formula: {e}")
            return formulas.get(shape_name, "Formula not found")
    
    def get_shape_explanation(self, shape_name):
        """
        Get explanation for calculating a shape's area
        
        Args:
            shape_name (str): Name of the shape
            
        Returns:
            str: Explanation text
        """
        explanations = {
            "Triangle": "To find the area of a triangle, multiply the base by the height, then divide by 2.",
            "RightTriangle": "A right triangle has one 90° angle. Multiply base by height and divide by 2.",
            "EquilateralTriangle": "An equilateral triangle has all sides equal. Use base and height in the formula.",
            "IsoscelesTriangle": "An isosceles triangle has two equal sides. Use base and height in the formula.",
            "Rectangle": "To find the area of a rectangle, multiply length by width.",
            "Square": "A square has all sides equal. Multiply side by itself (or square it).",
            "Circle": "To find the area of a circle, square the radius and multiply by π (3.14159).",
            "Parallelogram": "To find the area of a parallelogram, multiply base by height.",
            "Trapezoid": "To find the area of a trapezoid, add both parallel sides, multiply by height, then divide by 2."
        }
        
        try:
            shape_class = self.onto.search_one(iri=f"*{shape_name}")
            if shape_class:
                for individual in self.onto.individuals():
                    if hasattr(individual, 'is_a') and shape_class in individual.is_a:
                        if hasattr(individual, 'explanation') and individual.explanation:
                            return individual.explanation[0]
            
            return explanations.get(shape_name, "No explanation available.")
        except Exception as e:
            print(f"Error getting explanation: {e}")
            return explanations.get(shape_name, "No explanation available.")
    
    def get_step_by_step_guide(self, shape_name):
        """
        Get step-by-step calculation guide
        
        Args:
            shape_name (str): Name of the shape
            
        Returns:
            str: Step-by-step guide
        """
        guides = {
            "Triangle": "Step 1: Identify the base and height\nStep 2: Multiply base by height\nStep 3: Divide the result by 2",
            "RightTriangle": "Step 1: Identify the base and height\nStep 2: Multiply base by height\nStep 3: Divide the result by 2",
            "EquilateralTriangle": "Step 1: Identify the base and height\nStep 2: Multiply base by height\nStep 3: Divide the result by 2",
            "IsoscelesTriangle": "Step 1: Identify the base and height\nStep 2: Multiply base by height\nStep 3: Divide the result by 2",
            "Rectangle": "Step 1: Identify length and width\nStep 2: Multiply length by width\nStep 3: The result is your area",
            "Square": "Step 1: Identify the side length\nStep 2: Multiply side by itself\nStep 3: The result is your area",
            "Circle": "Step 1: Identify the radius\nStep 2: Square the radius (multiply by itself)\nStep 3: Multiply by π (3.14159)",
            "Parallelogram": "Step 1: Identify base and height\nStep 2: Multiply base by height\nStep 3: The result is your area",
            "Trapezoid": "Step 1: Identify both bases and height\nStep 2: Add the two bases\nStep 3: Multiply by height\nStep 4: Divide by 2"
        }
        
        return guides.get(shape_name, "No guide available.")
    
    def get_required_parameters(self, shape_name):
        """
        Get required parameters for a shape
        
        Args:
            shape_name (str): Name of the shape
            
        Returns:
            list: List of parameter names
        """
        parameters = {
            "Triangle": ["base", "height"],
            "RightTriangle": ["base", "height"],
            "EquilateralTriangle": ["base", "height"],
            "IsoscelesTriangle": ["base", "height"],
            "Rectangle": ["length", "width"],
            "Square": ["side"],
            "Circle": ["radius"],
            "Parallelogram": ["base", "height"],
            "Trapezoid": ["base1", "base2", "height"]
        }
        
        return parameters.get(shape_name, [])
    
    def calculate_area(self, shape_name, parameters):
        """
        Calculate area based on shape and parameters
        
        Args:
            shape_name (str): Name of the shape
            parameters (dict): Dictionary of parameter values
            
        Returns:
            float: Calculated area
        """
        try:
            if shape_name in ["Triangle", "RightTriangle", "EquilateralTriangle", "IsoscelesTriangle"]:
                return 0.5 * parameters["base"] * parameters["height"]
            
            elif shape_name == "Rectangle":
                return parameters["length"] * parameters["width"]
            
            elif shape_name == "Square":
                return parameters["side"] * parameters["side"]
            
            elif shape_name == "Circle":
                return 3.14159 * parameters["radius"] * parameters["radius"]
            
            elif shape_name == "Parallelogram":
                return parameters["base"] * parameters["height"]
            
            elif shape_name == "Trapezoid":
                return 0.5 * (parameters["base1"] + parameters["base2"]) * parameters["height"]
            
            else:
                return 0
        except Exception as e:
            print(f"Error calculating area: {e}")
            return 0
    
    def get_example_problems(self, shape_name):
        """
        Get example problems for a shape
        
        Args:
            shape_name (str): Name of the shape
            
        Returns:
            list: List of example problem texts
        """
        try:
            shape_class = self.onto.search_one(iri=f"*{shape_name}")
            examples = []
            
            if shape_class:
                for individual in self.onto.individuals():
                    if hasattr(individual, 'is_a') and shape_class in individual.is_a:
                        if hasattr(individual, 'exampleProblem') and individual.exampleProblem:
                            examples.append(individual.exampleProblem[0])
            
            return examples if examples else [f"No example problems available for {shape_name}"]
        except Exception as e:
            print(f"Error getting examples: {e}")
            return [f"No example problems available for {shape_name}"]