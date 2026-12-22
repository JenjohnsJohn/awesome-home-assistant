# awesome-home-assistant

**Developer preview · MIT**

## Purpose

Reduce synthetic Home Assistant entity events into a current-state view. This compact, original exercise turns the curated reading list into a reproducible decision or invariant.

## Official reading path

- [Home Assistant state object](https://developers.home-assistant.io/docs/dev_101_states/)
- [Home Assistant automation basics](https://www.home-assistant.io/docs/automation/basics/)

## Reproduce

Prerequisites: Python 3.12 or later.

Run:

```sh
python -m unittest -v
```

The tests use small synthetic inputs, require no credentials, and make no network calls.

## Example

Run the command above to verify the documented invariant. Change one synthetic input, rerun the checks, and compare the resulting decision.

## Limitations

This offline model does not connect to Home Assistant, discover devices, call services, store history or make safety-critical automation decisions.

## Project documents

[Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT License](LICENSE)

