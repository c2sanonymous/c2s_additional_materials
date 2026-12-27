import os
import time
import tomli
import argparse
from pathlib import Path
from datetime import datetime

from ...utils import (
    log_warning,
    ENVIRONMENT_STATEMENT_FILE_NAME, CONTEXT_SCHEMA_FILE_NAME, INPUT_DIR
)
from .. import LOGGER_NAME
from ...utils import log_info
from .invent import invent
from .invent_ias import get_similarity_checker
from .llm_agent import read_openrouter_max_tokens
from . import INVENTOR_OUTPUT_DIR


def parse_args():
    parser = argparse.ArgumentParser(description='inventor arguments parser')
    
    parser.add_argument('--scenario', '-s', required=True, type=str, help='specify the scenario')
    parser.add_argument('--invent-times', type=int, default=10, help='invention times')
    parser.add_argument('--existing-dirs', type=lambda x: [item.strip() for item in x.split(',')], help='comma-separated names of previous run directories under outputs/invention/inventor/<scenario>/ whose templates are used to avoid duplicates')
    parser.add_argument('--disable-similarity-check', action='store_false', dest='similarity_check', default=True, help='corresponds to similarity checking (SC) in the paper')
    parser.add_argument('--disable-semantic-validation', action='store_false', dest='semantic_validation', default=True, help='disable semantic validation (enabled by default), including the unit validation (UV) mechanism described in the paper')
    parser.add_argument('--disable-parameter-domain-discretization', action='store_false', dest='parameter_domain_discretization', default=True, help='corresponds to parameter domain discretization (PD) in the paper')
    parser.add_argument('--disable-solution-quality-optimization', action='store_false', dest='solution_quality_optimization', default=True, help='corresponds to predicate sensitivity enhancement (PE) in the paper')
    
    args = parser.parse_args()
    
    if args.existing_dirs:
        existing_dirs = []
        for dir in args.existing_dirs:
            dir_path = INVENTOR_OUTPUT_DIR / args.scenario / dir
            if not dir_path.exists():
                log_warning(LOGGER_NAME, f"Existing directory {dir_path} does not exist, ignored")
            else:
                existing_dirs.append(dir_path)
        args.existing_dirs = existing_dirs
    
    return args

def run(args):
    
    def _check_input_files(input_dir: Path) -> None:
        # Check the environment statement
        environment_statement_path = input_dir / ENVIRONMENT_STATEMENT_FILE_NAME
        if not environment_statement_path.exists():
            raise FileNotFoundError(f"Environment statement file {environment_statement_path} does not exist")
        
        # Check the context schema
        context_schema_path = input_dir / CONTEXT_SCHEMA_FILE_NAME
        if not context_schema_path.exists():
            raise FileNotFoundError(f"Context schema file {context_schema_path} does not exist")
        with open(context_schema_path, 'rb') as f:
            context_schema = tomli.load(f)['context_definitions']
            if 'description' not in context_schema:
                raise ValueError(f"description is not defined in {context_schema_path}")
            if 'fields' not in context_schema:
                raise ValueError(f"fields is not defined in {context_schema_path}")
            if 'explanation' not in context_schema:
                raise ValueError(f"explanation is not defined in {context_schema_path}")
            
            for field_name, field_info in context_schema['fields'].items():
                if 'description' not in field_info:
                    raise ValueError(f"description for field {field_name} is not defined in {context_schema_path}")
                if 'type' not in field_info:
                    raise ValueError(f"type for field {field_name} is not defined in {context_schema_path}")
                if field_info['type'] not in ['int', 'float', 'str']:
                    raise ValueError(f"type for field {field_name} is not int, float, or str in {context_schema_path}")
                if field_info['type'] in ['int', 'float']:
                    if 'unit' not in field_info:
                        raise ValueError(f"unit for field {field_name} is not defined in {context_schema_path}")
        
    def _set_output_dir(args) -> Path:
        
        def _encode_tech_configs() -> str:
            encoded = ''
            if args.similarity_check:
                encoded += '1'
            else:
                encoded += '0'
            
            if args.semantic_validation:
                encoded += '1'
            else:
                encoded += '0'
                
            if args.parameter_domain_discretization:
                encoded += '1'
            else:
                encoded += '0'

            if args.solution_quality_optimization:
                encoded += '1'
            else:
                encoded += '0'
            return encoded
            
        output_dir_name = f'{datetime.now():%Y%m%d%H%M%S}_{_encode_tech_configs()}_{args.invent_times}'
        output_dir = INVENTOR_OUTPUT_DIR / args.scenario / output_dir_name
        output_dir.mkdir(parents=True, exist_ok=True)
        return output_dir
    
    start_time = time.time()

    # Find input directory corresponding to scenario and check necessary files
    input_dir = INPUT_DIR / args.scenario
    if not input_dir.exists():
        raise FileNotFoundError(f"input directory {input_dir} does not exist")

    _check_input_files(input_dir)
    if os.getenv("C2S_MODEL", "").lower().startswith("openrouter:"):
        read_openrouter_max_tokens()
    output_dir = _set_output_dir(args)
    
    # Load the similarity model before timing template synthesis.
    if args.similarity_check:
        get_similarity_checker()
    
    invention_start_time = time.time()
    for invention_index in range(args.invent_times):
        invent(invention_index, input_dir, output_dir, args.existing_dirs, args.similarity_check, args.semantic_validation, args.parameter_domain_discretization)
    invention_end_time = time.time()
    log_info(LOGGER_NAME, f"Invention done in {invention_end_time - invention_start_time} seconds")

    end_time = time.time()
    log_info(LOGGER_NAME, f"Invention done in {end_time - start_time} seconds")
    
    return output_dir

if __name__ == "__main__":
    args = parse_args()
    run(args)
