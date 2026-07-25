.PHONY: ci-intake ci-development ci-staging validate

validate:
	python3 scripts/ci/validate_blueprint.py

ci-intake: validate
	python3 -m unittest discover -s tests -v

ci-development: ci-intake
	python3 -m compileall -q scripts

ci-staging: ci-development
	python3 scripts/ci/emit_evidence.py --tier staging --output /tmp/evidence-staging.json
