# Azure Synapse Setup Guide

## Prerequisites

### System Requirements
- Python 3.8+
- Docker and Docker Compose
- Git
- 4GB RAM minimum
- 5GB free disk space

## Installation Steps

### 1. Clone Repository
```bash
git clone https://github.com/your-org/azure synapse-fincrime-demo.git
cd azure synapse-fincrime-demo
```

### 2. Environment Setup
```bash
./scripts/setup.sh
```

### 3. Configuration
```bash
# Edit configuration
nano config/config.yaml
```

### 4. Run Demo
```bash
./scripts/run_demo.sh
```

## Troubleshooting

### Common Issues

1. **Python Environment Issues**
   - Ensure Python 3.8+ is installed
   - Run: `python3 --version`

2. **Missing Dependencies**
   - Run: `pip install -r requirements.txt`

3. **Permission Issues**
   - Run: `chmod +x scripts/*.sh`
