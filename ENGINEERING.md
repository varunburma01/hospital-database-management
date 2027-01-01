# Relational integrity and appointment lifecycle

## Design

schema.sql creates seven tables; sample.sql uses fictional records; queries.sql joins normalized entities. The active-slot partial unique indexes constrain both staff and patient for scheduled rows. Cancelled slots can be reused; reactivating a conflicting appointment is rejected by SQLite.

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

## Evidence and boundaries

15 local checks cover foreign keys, indexes, status transitions, patient/staff conflicts and integrity. Exact string slots are used; no duration or timezone-overlap model exists.

## Next validation

Test interval overlap, concurrency and rollback in a future transaction-aware service.

See [CI runs](https://github.com/varunburma01/hospital-database-management/actions) for commit-specific test and container status.
