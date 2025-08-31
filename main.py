#!/usr/bin/env python3
"""
EvoSphere Main Application

Production-ready main entry point for the EvoSphere evolutionary bio-compiler.
Coordinates all six patent innovations into a unified system.

Usage:
    python -m evosphere --help
    python main.py --help

Authors: Krishna Bajpai and Vedanshi Gupta
"""

import sys
import os
import json
import time
import logging
import argparse
from pathlib import Path
from typing import Dict, Any, Optional

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

try:
    # Import all EvoSphere components
    from evosphere import (
        EvoSphere,
        QuantumEvolutionEngine, 
        AdaptiveEvolutionaryGraph,
        EvolutionaryBioCompiler,
        SmartEvolutionaryPathwayDesigner,
        EDAL,
        CECE,
        get_system_info,
        get_patent_info
    )
except ImportError as e:
    print(f"Critical Error: Could not import EvoSphere components: {e}")
    print("Please ensure all dependencies are installed:")
    print("pip install -e .")
    sys.exit(1)

class EvoSphereApplication:
    """Main EvoSphere application coordinator."""
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """Initialize the EvoSphere application."""
        self.config = config or self._load_default_config()
        self.components = {}
        self.logger = self._setup_logging()
        self.initialized = False
        
        self.logger.info("EvoSphere Application Starting...")
        self.logger.info("Patent Innovations: HQESE, MRAEG, EvoByte, SEPD, EDAL, CECE")
    
    def _setup_logging(self) -> logging.Logger:
        """Setup application logging."""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.StreamHandler(sys.stdout),
                logging.FileHandler('evosphere.log')
            ]
        )
        return logging.getLogger('evosphere.main')
    
    def _load_default_config(self) -> Dict[str, Any]:
        """Load default configuration."""
        return {
            'evolution': {
                'population_size': 100,
                'mutation_rate': 0.01,
                'selection_pressure': 0.7,
                'max_generations': 1000
            },
            'quantum': {
                'num_qubits': 10,
                'backend': 'qasm_simulator',
                'shots': 1024,
                'enable_optimization': True
            },
            'graph': {
                'initial_nodes': 20,
                'max_nodes': 1000,
                'adaptation_rate': 0.1,
                'pruning_threshold': 0.01
            },
            'compiler': {
                'target_language': 'python',
                'optimization_level': 2,
                'target_platform': 'cpu',
                'enable_vectorization': True
            },
            'designer': {
                'enable_irl': True,
                'enable_constraints': True,
                'optimization_method': 'genetic_algorithm',
                'target_efficiency': 0.8
            },
            'assimilation': {
                'state_dim': 20,
                'observation_dim': 15,
                'enable_real_time': True,
                'enable_uncertainty': True,
                'fusion_method': 'kalman_filter'
            },
            'coupling': {
                'default_scales': ['molecular', 'organismal', 'population', 'ecosystem'],
                'coupling_strength': 0.5,
                'enable_feedback': True,
                'enable_emergence_detection': True,
                'integration_method': 'adaptive_runge_kutta'
            }
        }
    
    def initialize_system(self, enable_components: Optional[list] = None) -> bool:
        """Initialize EvoSphere system with selected components."""
        try:
            if enable_components is None:
                enable_components = ['core', 'quantum', 'graph', 'compiler', 'designer', 'assimilation', 'coupling']
            
            self.logger.info(f"Initializing components: {enable_components}")
            
            # Initialize core engine
            if 'core' in enable_components:
                self.logger.info("Initializing Core Evolution Engine...")
                self.components['core'] = EvoSphere(
                    population_size=self.config['evolution']['population_size'],
                    mutation_rate=self.config['evolution']['mutation_rate'],
                    selection_pressure=self.config['evolution']['selection_pressure']
                )
                self.logger.info("✓ Core engine initialized")
            
            # Initialize quantum engine (HQESE)
            if 'quantum' in enable_components:
                self.logger.info("Initializing HQESE Quantum Engine...")
                self.components['quantum'] = QuantumEvolutionEngine(
                    num_qubits=self.config['quantum']['num_qubits'],
                    evolution_steps=self.config['evolution']['max_generations'],
                    backend=self.config['quantum']['backend']
                )
                self.logger.info("✓ HQESE quantum engine initialized")
            
            # Initialize adaptive graphs (MRAEG)
            if 'graph' in enable_components:
                self.logger.info("Initializing MRAEG Adaptive Graphs...")
                self.components['graph'] = AdaptiveEvolutionaryGraph(
                    initial_nodes=self.config['graph']['initial_nodes'],
                    max_nodes=self.config['graph']['max_nodes'],
                    adaptation_rate=self.config['graph']['adaptation_rate']
                )
                self.logger.info("✓ MRAEG adaptive graphs initialized")
            
            # Initialize bio-compiler (EvoByte)
            if 'compiler' in enable_components:
                self.logger.info("Initializing EvoByte Compiler...")
                self.components['compiler'] = EvolutionaryBioCompiler()
                self.logger.info("✓ EvoByte compiler initialized")
            
            # Initialize pathway designer (SEPD)
            if 'designer' in enable_components:
                self.logger.info("Initializing SEPD Pathway Designer...")
                self.components['designer'] = SmartEvolutionaryPathwayDesigner(
                    enable_irl=self.config['designer']['enable_irl'],
                    enable_constraints=self.config['designer']['enable_constraints']
                )
                self.logger.info("✓ SEPD pathway designer initialized")
            
            # Initialize data assimilation (EDAL)
            if 'assimilation' in enable_components:
                self.logger.info("Initializing EDAL Data Assimilation...")
                self.components['assimilation'] = EDAL(
                    state_dim=self.config['assimilation']['state_dim'],
                    observation_dim=self.config['assimilation']['observation_dim'],
                    enable_real_time=self.config['assimilation']['enable_real_time'],
                    enable_uncertainty=self.config['assimilation']['enable_uncertainty']
                )
                self.logger.info("✓ EDAL data assimilation initialized")
            
            # Initialize cross-scale coupling (CECE)
            if 'coupling' in enable_components:
                self.logger.info("Initializing CECE Coupling Engine...")
                self.components['coupling'] = CECE(
                    scales=self.config['coupling']['default_scales'],
                    enable_feedback=self.config['coupling']['enable_feedback'],
                    enable_emergence_detection=self.config['coupling']['enable_emergence_detection'],
                    coupling_strength=self.config['coupling']['coupling_strength']
                )
                self.logger.info("✓ CECE coupling engine initialized")
            
            self.initialized = True
            self.logger.info(f"🎉 EvoSphere system initialized with {len(self.components)} components")
            return True
        
        except Exception as e:
            self.logger.error(f"❌ System initialization failed: {e}")
            return False
    
    def run_integrated_evolution(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Run integrated evolution using all available components."""
        if not self.initialized:
            raise RuntimeError("System not initialized. Call initialize_system() first.")
        
        self.logger.info("🧬 Starting integrated evolutionary optimization...")
        
        start_time = time.time()
        results = {
            'start_time': start_time,
            'components_used': [],
            'results': {}
        }
        
        try:
            # Core evolution
            if 'core' in self.components:
                self.logger.info("Running core evolution...")
                core_results = self.components['core'].evolve(
                    target_sequences=input_data.get('target_sequences', ['ATCG']),
                    target_fitness=input_data.get('target_fitness', [0.8]),
                    max_generations=input_data.get('max_generations', 100)
                )
                results['results']['core'] = core_results
                results['components_used'].append('core')
            
            # Quantum enhancement
            if 'quantum' in self.components and input_data.get('use_quantum', False):
                self.logger.info("Applying quantum enhancement...")
                quantum_results = self.components['quantum'].run_quantum_evolution()
                results['results']['quantum'] = quantum_results
                results['components_used'].append('quantum')
            
            # Graph network processing
            if 'graph' in self.components and input_data.get('use_graph', False):
                self.logger.info("Processing with adaptive graphs...")
                graph_results = self.components['graph'].evolve_network(
                    fitness_landscape=results.get('results', {}).get('core', {}).get('fitness_landscape', [])
                )
                results['results']['graph'] = graph_results
                results['components_used'].append('graph')
            
            # Bio-compilation
            if 'compiler' in self.components and input_data.get('compile_code', False):
                bio_code = input_data.get('bio_code', 'evolve protein stability')
                self.logger.info(f"Compiling bio-code: {bio_code}")
                compilation_results = self.components['compiler'].compile_bio_code(
                    bio_code=bio_code,
                    target_language=input_data.get('target_language', 'python')
                )
                results['results']['compiler'] = compilation_results
                results['components_used'].append('compiler')
            
            # Pathway design
            if 'designer' in self.components and input_data.get('design_pathway', False):
                self.logger.info("Designing biological pathway...")
                design_results = self.components['designer'].design_pathway(
                    pathway_type=input_data.get('pathway_type', 'metabolic'),
                    target_efficiency=input_data.get('target_efficiency', 0.8)
                )
                results['results']['designer'] = design_results
                results['components_used'].append('designer')
            
            # Data assimilation
            if 'assimilation' in self.components and input_data.get('assimilate_data', False):
                self.logger.info("Processing data with EDAL...")
                # Would process real data in production
                assimilation_results = {'processed_observations': 0, 'fusion_applied': False}
                results['results']['assimilation'] = assimilation_results
                results['components_used'].append('assimilation')
            
            # Cross-scale coupling
            if 'coupling' in self.components and input_data.get('cross_scale_coupling', False):
                self.logger.info("Running cross-scale coupling analysis...")
                coupling_results = self.components['coupling'].evolve_coupled_system(
                    time_steps=input_data.get('coupling_steps', 100),
                    dt=0.1
                )
                results['results']['coupling'] = coupling_results
                results['components_used'].append('coupling')
            
            # Finalize results
            end_time = time.time()
            results['end_time'] = end_time
            results['total_time'] = end_time - start_time
            results['success'] = True
            
            self.logger.info(f"✓ Integrated evolution completed in {results['total_time']:.3f}s")
            self.logger.info(f"✓ Components used: {results['components_used']}")
            
            return results
        
        except Exception as e:
            self.logger.error(f"❌ Integrated evolution failed: {e}")
            results['error'] = str(e)
            results['success'] = False
            return results
    
    def get_system_status(self) -> Dict[str, Any]:
        """Get comprehensive system status."""
        status = {
            'timestamp': time.time(),
            'initialized': self.initialized,
            'components': {},
            'system_info': get_system_info(),
            'patent_info': get_patent_info()
        }
        
        # Get status from each component
        for name, component in self.components.items():
            try:
                if hasattr(component, 'get_system_status'):
                    status['components'][name] = component.get_system_status()
                elif hasattr(component, 'get_engine_status'):
                    status['components'][name] = component.get_engine_status()
                elif hasattr(component, 'get_compiler_status'):
                    status['components'][name] = component.get_compiler_status()
                elif hasattr(component, 'get_designer_status'):
                    status['components'][name] = component.get_designer_status()
                elif hasattr(component, 'get_network_status'):
                    status['components'][name] = component.get_network_status()
                else:
                    status['components'][name] = {
                        'status': 'operational',
                        'type': type(component).__name__
                    }
            except Exception as e:
                status['components'][name] = {
                    'status': 'error',
                    'error': str(e)
                }
        
        return status
    
    def save_results(self, results: Dict[str, Any], output_path: Optional[Path] = None):
        """Save evolution results to file."""
        if output_path is None:
            timestamp = int(time.time())
            output_path = Path.cwd() / f"evosphere_results_{timestamp}.json"
        
        try:
            with open(output_path, 'w') as f:
                json.dump(results, f, indent=2, default=str)
            
            self.logger.info(f"✓ Results saved to: {output_path}")
            return str(output_path)
        
        except Exception as e:
            self.logger.error(f"❌ Failed to save results: {e}")
            return None

def main():
    """Main application entry point."""
    parser = argparse.ArgumentParser(
        description='EvoSphere - Quantum-Enhanced Evolutionary Bio-Compiler',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Run complete system
  python main.py --all-components --input-data examples/data.json
  
  # Run specific components  
  python main.py --quantum --graph --compile-code "evolve enzyme activity"
  
  # System status
  python main.py --status
  
  # Run with custom config
  python main.py --config evosphere.toml --design-pathway metabolic

Authors: Krishna Bajpai and Vedanshi Gupta
Patent Innovations: HQESE, MRAEG, EvoByte, SEPD, EDAL, CECE
        """
    )
    
    # Component selection
    parser.add_argument('--all-components', action='store_true',
                       help='Enable all patent components')
    parser.add_argument('--quantum', action='store_true',
                       help='Enable quantum evolution (HQESE)')
    parser.add_argument('--graph', action='store_true',
                       help='Enable adaptive graphs (MRAEG)')
    parser.add_argument('--compiler', action='store_true',
                       help='Enable bio-compiler (EvoByte)')
    parser.add_argument('--designer', action='store_true',
                       help='Enable pathway designer (SEPD)')
    parser.add_argument('--assimilation', action='store_true',
                       help='Enable data assimilation (EDAL)')
    parser.add_argument('--coupling', action='store_true',
                       help='Enable cross-scale coupling (CECE)')
    
    # Evolution parameters
    parser.add_argument('--evolution-steps', type=int, default=1000,
                       help='Number of evolution steps')
    parser.add_argument('--population-size', type=int, default=100,
                       help='Population size')
    parser.add_argument('--mutation-rate', type=float, default=0.01,
                       help='Mutation rate')
    
    # Input/output
    parser.add_argument('--input-data', type=str,
                       help='Input data file (JSON format)')
    parser.add_argument('--output-dir', type=str,
                       help='Output directory for results')
    parser.add_argument('--config', type=str,
                       help='Configuration file path')
    
    # Operations
    parser.add_argument('--status', action='store_true',
                       help='Show system status and exit')
    parser.add_argument('--compile-code', type=str,
                       help='Bio-code to compile')
    parser.add_argument('--design-pathway', type=str,
                       help='Pathway type to design')
    parser.add_argument('--cross-scale-coupling', action='store_true',
                       help='Run cross-scale coupling analysis')
    
    # System options
    parser.add_argument('--verbose', '-v', action='store_true',
                       help='Enable verbose output')
    parser.add_argument('--save-trajectory', action='store_true',
                       help='Save evolution trajectory')
    
    args = parser.parse_args()
    
    try:
        # Load configuration
        config = None
        if args.config:
            config_path = Path(args.config)
            if config_path.exists():
                if config_path.suffix == '.json':
                    with open(config_path) as f:
                        config = json.load(f)
                elif config_path.suffix == '.toml':
                    try:
                        import tomli
                        with open(config_path, 'rb') as f:
                            config = tomli.load(f)
                    except ImportError:
                        print("TOML config requires tomli package: pip install tomli")
                        sys.exit(1)
        
        # Create application
        app = EvoSphereApplication(config=config)
        
        # Handle status request
        if args.status:
            print("\n🔍 EvoSphere System Status")
            print("=" * 50)
            
            system_info = get_system_info()
            print(f"Name: {system_info['name']}")
            print(f"Version: {system_info['version']}")
            print(f"Authors: {', '.join(system_info['authors'])}")
            print(f"License: {system_info['license']}")
            
            print(f"\nPatent Innovations:")
            patent_info = get_patent_info()
            for innovation in patent_info['innovations']:
                print(f"  • {innovation}")
            
            print(f"\nComponents:")
            for name, description in system_info['components'].items():
                print(f"  • {name.upper()}: {description}")
            
            print("=" * 50)
            return
        
        # Determine components to enable
        enable_components = []
        if args.all_components:
            enable_components = ['core', 'quantum', 'graph', 'compiler', 'designer', 'assimilation', 'coupling']
        else:
            enable_components.append('core')  # Always include core
            if args.quantum:
                enable_components.append('quantum')
            if args.graph:
                enable_components.append('graph')
            if args.compiler:
                enable_components.append('compiler')
            if args.designer:
                enable_components.append('designer')
            if args.assimilation:
                enable_components.append('assimilation')
            if args.coupling:
                enable_components.append('coupling')
        
        # Initialize system
        print("🚀 Initializing EvoSphere system...")
        if not app.initialize_system(enable_components):
            print("❌ System initialization failed")
            sys.exit(1)
        
        # Prepare input data
        input_data = {}
        
        if args.input_data:
            input_path = Path(args.input_data)
            if input_path.exists():
                with open(input_path) as f:
                    input_data = json.load(f)
            else:
                print(f"❌ Input data file not found: {args.input_data}")
                sys.exit(1)
        
        # Add command line parameters to input data
        input_data.update({
            'max_generations': args.evolution_steps,
            'population_size': args.population_size,
            'mutation_rate': args.mutation_rate,
            'use_quantum': args.quantum or args.all_components,
            'use_graph': args.graph or args.all_components,
            'compile_code': bool(args.compile_code),
            'bio_code': args.compile_code,
            'design_pathway': bool(args.design_pathway),
            'pathway_type': args.design_pathway,
            'cross_scale_coupling': args.cross_scale_coupling or args.all_components,
            'save_trajectory': args.save_trajectory
        })
        
        # Run integrated evolution
        print("🔬 Running integrated evolutionary optimization...")
        results = app.run_integrated_evolution(input_data)
        
        # Setup output directory
        if args.output_dir:
            output_path = Path(args.output_dir)
            output_path.mkdir(parents=True, exist_ok=True)
        else:
            output_path = Path.cwd() / "evosphere_output"
            output_path.mkdir(exist_ok=True)
        
        # Save results
        results_file = output_path / f"evolution_results_{int(time.time())}.json"
        saved_path = app.save_results(results, results_file)
        
        # Display summary
        if results.get('success', False):
            print("\n🎉 Evolution completed successfully!")
            print(f"✓ Components used: {', '.join(results['components_used'])}")
            print(f"✓ Total time: {results['total_time']:.3f}s")
            print(f"✓ Results saved to: {saved_path}")
            
            if args.verbose:
                print(f"\n📊 Detailed Results:")
                for component, component_results in results['results'].items():
                    print(f"  {component.upper()}:")
                    if isinstance(component_results, dict):
                        for key, value in component_results.items():
                            if isinstance(value, (int, float, str, bool)):
                                print(f"    {key}: {value}")
        else:
            print(f"❌ Evolution failed: {results.get('error', 'Unknown error')}")
            sys.exit(1)
    
    except KeyboardInterrupt:
        print("\n👋 EvoSphere interrupted by user")
    
    except Exception as e:
        print(f"❌ Critical error: {e}")
        if args.verbose:
            import traceback
            traceback.print_exc()
        sys.exit(1)

if __name__ == '__main__':
    main()
