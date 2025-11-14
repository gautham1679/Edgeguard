# ----------------------------------------
# Run this script INSIDE the "edgeguard" folder
# It will create all internal folders & files
# ----------------------------------------

$folders = @(
    ".dvc",
    "dvc_remote",
    "data\raw",
    "data\processed",
    "mlruns",
    "airflow\dags",
    "airflow\plugins",
    "api",
    "training",
    "ingestion",
    "monitoring\prometheus",
    "monitoring\grafana\provisioning",
    "notebooks",
    "scripts",
    "docs"
)

foreach ($folder in $folders) {
    New-Item -ItemType Directory -Force -Path $folder | Out-Null
}

# ----------------------------------------
# Create empty placeholder files
# ----------------------------------------

$files = @(
    "README.md",
    "docker-compose.yml",
    ".env",
    "dvc.yaml",
    "params.yaml",

    "airflow\Dockerfile",
    "airflow\dags\monitor_drift_dag.py",
    "airflow\dags\train_and_deploy_dag.py",
    "airflow\requirements.txt",

    "api\Dockerfile",
    "api\app.py",
    "api\model_loader.py",
    "api\requirements.txt",
    "api\prometheus_metrics.py",

    "training\Dockerfile",
    "training\train.py",
    "training\preprocess.py",
    "training\feature_utils.py",
    "training\requirements.txt",
    "training\scoring.py",

    "ingestion\simulate_sensors.py",
    "ingestion\requirements.txt",

    "monitoring\prometheus\prometheus.yml",

    "notebooks\exploratory.ipynb",

    "scripts\run_ingest.sh",
    "scripts\run_local_training.sh",
    "scripts\deploy_local.sh",

    "docs\architecture.md",
    "docs\troubleshooting.md"
)

foreach ($file in $files) {
    New-Item -ItemType File -Force -Path $file | Out-Null
}

Write-Host "EdgeGuard internal folder structure created successfully!"
