# Public checks

The checker validates the public work definitions against the deliberately small
subset of JSON Schema used by NOID `0.1`.

It uses only the Python standard library and operates only on files in this
repository.

Run from the repository root:

```sh
python3 -B checks/validate.py
python3 -B teams/harbour-bicycle-refund/run_demo.py
python3 -B -m unittest checks/test_validate.py
python3 -B checks/check_repository.py
```

Passing these checks means the JSON documents have the declared shape and the
public tree is internally consistent. It does not prove that a described
control is adequate, implemented or effective.
