# Engineering and reproduction guide

## Architecture

Fictional rows → SQLite constraints → reporting queries.

## Reproduce

Use Python 3.12. All examples use educational data; no credentials or real personal data are required.

```sh

python -m unittest -v test_schema
python demo.py
```

## Container demo

```sh
docker build -t portfolio-demo .
docker run --rm portfolio-demo
```

## Release gates

- The workflow runs actual tests and builds the container; check Actions for run status. A checked-in workflow does not establish a passing result.
- Review dependencies and scan for secrets before publishing.
- Keep private until the repository owner approves public visibility.
- This AI-assisted demo is not a production deployment or evidence of independent candidate implementation.
