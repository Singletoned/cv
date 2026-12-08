DOCKER_RUN = HOST_UID=$$(id -u) HOST_GID=$$(id -g) docker compose run --rm --build cv

.PHONY: build ats-check

build: ## Build every CV version into dist/, and the AI version into the repo root
	$(DOCKER_RUN) python scripts/build.py

# args: advert
ats-check: build ## List terms in a job advert (a file in this repo) missing from each CV
	@test -n "$(advert)" || { echo "usage: make ats-check advert=tmp/job.txt"; exit 1; }
	$(DOCKER_RUN) python scripts/ats_check.py "$(advert)"
