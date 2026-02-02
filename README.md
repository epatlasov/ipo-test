# IPO Monitor

Automated daily alert for significant U.S. IPOs (offer amount > $200M).

## Architecture

```
EventBridge (9 AM Dubai) → Lambda → SES Email
                             ↓
                        Nasdaq API
```

## Setup

### Prerequisites
- AWS CLI configured
- Terraform installed
- Python 3.11
- [uv](https://docs.astral.sh/uv/) package manager
- Verified email addresses in SES

### Install Dependencies

```bash
uv sync
```

### Test Locally

```bash
uv run pytest -v
```

### Build Lambda Package

```bash
make build
```

### Deploy

```bash
cd terraform
terraform init
terraform plan -var="to_email=you@example.com" -var="from_email=sender@example.com"
terraform apply -var="to_email=you@example.com" -var="from_email=sender@example.com"
```

### Manual Invoke

```bash
aws lambda invoke --function-name ipo-monitor output.json
cat output.json
```

## Configuration

| Variable | Description |
|----------|-------------|
| `TO_EMAIL` | Recipient email address |
| `FROM_EMAIL` | Sender email (must be verified in SES) |

## Design Decisions

- Single Lambda for simplicity (no microservices overhead)
- Stateless operation (no database needed)
- Python for library ecosystem
- Terraform for reproducible infrastructure
- Python as a lean Lambda runtime: simpler scripts, faster cold starts
- uv for fast, modern dependency management
