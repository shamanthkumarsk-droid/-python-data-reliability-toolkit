# Python Data Reliability Toolkit

An open-source Python toolkit designed to help developers
detect data integrity problems and improve the reliability
of data collection and processing systems.

## Current Features

- Streaming SHA-256 file fingerprint calculation.
- File integrity verification against expected fingerprints.
- Detection of modified files.
- Memory-efficient processing of large files.
- No external Python dependencies.

## Quick Start

Use Python 3.12 and run the following example from
the repository root.

```python
from reliability.integrity import calculate_sha256
from reliability.integrity import verify_sha256

fingerprint = calculate_sha256("sample.txt")
print(fingerprint)

is_valid = verify_sha256("sample.txt", fingerprint)
print(is_valid)
```

Create a sample.txt file before running this example.
For independent integrity verification, obtain the expected
fingerprint from a trusted source.

## Automated Testing

Run the tests from the repository root:

```bash
python -m unittest discover -s reliability/tests -v
```

Initial validation results:

- Known SHA-256 reference test: PASS
- Modified file detection test: PASS
- Total tests passed: 2
- Failures: 0

GitHub Actions automatically runs tests on repository changes.

## Development Roadmap

- [x] SHA-256 file integrity verification
- [x] Initial automated unit tests
- [x] Continuous integration
- [ ] Missing data detection
- [ ] Timestamp validation
- [ ] Connectivity monitoring
- [ ] Heartbeat monitoring
- [ ] Structured reliability reports
- [ ] Expanded edge-case testing
- [ ] Python package distribution

## Project Status

Early-stage development. The file integrity module is
implemented and initially tested. Other modules are planned
and are not yet available.

## Contributions

Bug reports, suggestions, test cases and contributions
are welcome through GitHub Issues and Pull Requests.

## License

Released under the MIT License.
See the LICENSE file for details.
