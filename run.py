import sys
from src.orchestrator.pipeline import AgenticPipeline

def main():
    if len(sys.argv) < 2:
        print("Usage: python run.py \"Analyze ROAS drop\"")
        sys.exit(1)

    query = sys.argv[1]
    pipeline = AgenticPipeline(config_path="config/config.yaml")
    pipeline.run(query)

if __name__ == "__main__":
    main()
