SPHINXBUILD   = sphinx-build
SOURCEDIR     = source
BUILDDIR      = build

html:
	$(SPHINXBUILD) -b html $(SOURCEDIR) docs

clean:
	rm -rf docs/_sources docs/_static/basic docs/.doctrees build

.PHONY: html clean
