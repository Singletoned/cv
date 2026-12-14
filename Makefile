-include .env

DOCKER_RUN = HOST_UID=$$(id -u) HOST_GID=$$(id -g) docker compose run --rm --build cv

.PHONY: build ats-check export

build: ## Build every CV version into dist/, and the AI version into the repo root
	$(DOCKER_RUN) python scripts/build.py

# args: advert
ats-check: build ## List terms in a job advert (a file in this repo) missing from each CV
	@test -n "$(advert)" || { echo "usage: make ats-check advert=tmp/job.txt"; exit 1; }
	$(DOCKER_RUN) python scripts/ats_check.py "$(advert)"

export: ## Copy the committed CVs into CV_EXPORT_DIR (set in .env), one subfolder per version
	@test -n "$(CV_EXPORT_DIR)" || { echo "Set CV_EXPORT_DIR in .env"; exit 1; }
	scripts/export.sh "$(CV_EXPORT_DIR)"
