%define srcname ocrmypdf
# TODO: wait for sphinxcontrib-mermaid
%def_without docs

Name: ocrmypdf
Version: 17.16.0
Release: alt1

Summary: Add an OCR text layer to scanned PDF files

License: MPL-2.0 AND Zlib
Group: Office
Url: https://github.com/ocrmypdf/OCRmyPDF

# Source-url: %__pypi_url %srcname
Source: %name-%version.tar

BuildArch: noarch

#ExcludeArch: %ix86

BuildRequires(pre): rpm-build-python3
BuildRequires: python3-module-hatchling
BuildRequires: python3-module-hatch-vcs
BuildRequires: python3-module-pi-heif


BuildRequires: ghostscript >= 9.50
BuildRequires: %_bindir/pdftotext
BuildRequires: pngquant >= 2.0.0
BuildRequires: tesseract >= 4.1.1
BuildRequires: tesseract-langpack-osd
#BuildRequires: tesseract-langpack-deu
BuildRequires: unpaper >= 6.1
BuildRequires: python3-devel

Requires: ghostscript >= 9.15
#Recommends:     pngquant >= 2.0.0
Requires: tesseract >= 4.1.1
Requires:     unpaper >= 6.1
# pikepdf.pdfa API, the version is not detected automatically
Requires: python3-module-pikepdf >= 10.15

%if_with docs
BuildRequires: python3-module-myst-parser
BuildRequires: python3-module-sphinx-issues
BuildRequires: python3-module-sphinx-reredirects
%endif

%description
OCRmyPDF adds an OCR text layer to scanned PDF files, allowing them to be
searched or copy-pasted.

%package doc
Summary: ocrmypdf documentation
License: CC-BY-SA-4.0
Group: Development/Documentation

%description doc
Documentation for ocrmypdf

%prep
%setup

subst 's|/usr/bin/env python$|/usr/bin/env python3|' examples/webservice.py

# Cleanup shebang and executable bits.
for f in src/%srcname/*.py src/%srcname/*/*.py; do
    sed -e '1{\@^#!%_bindir/env python@d}' $f > $f.new &&
    touch -r $f $f.new &&
    mv $f.new $f
    chmod -x $f
done

%build
%pyproject_build

%if_with docs
# generate html docs
subst 's|release = package_version.*|release = "%version"|' docs/conf.py
PYTHONPATH="$PWD/build/lib" sphinx-build-3 docs html
# remove the sphinx-build leftovers
rm -rfv html/.{doctrees,buildinfo}
%endif

%install
%pyproject_install

# Install completion files.
install -Dpm 0644 misc/completion/ocrmypdf.bash %buildroot%_datadir/bash-completion/completions/ocrmypdf
install -Dpm 0644 misc/completion/ocrmypdf.fish %buildroot%_datadir/fish/vendor_completions.d/ocrmypdf.fish

# Upstream guards watcher imports as extras. Make them visible to py3req
# for our standalone command, including the lazy Cyclopts help parser.
cat > %buildroot%_bindir/%name-watcher <<'PYTHON'
#!/usr/bin/python3
import cyclopts
import docstring_parser
import dotenv
import watchfiles
from ocrmypdf.watcher import run

run()
PYTHON
chmod 0755 %buildroot%_bindir/%name-watcher

# The launcher resolves _webservice.py relative to its own real path.
install -Dpm 0755 examples/webservice.py %buildroot%_datadir/%name/webservice.py
install -Dpm 0644 examples/_webservice.py %buildroot%_datadir/%name/_webservice.py
ln -s %_datadir/%name/webservice.py %buildroot%_bindir/%name-webservice

%check
k="${k-}${k+ and }not test_tesseract_config_invalid"

#pytest -ra -n auto --runslow -k "${k-}"

%files
%doc README.md LICENSE
%_bindir/ocrmypdf
%_bindir/ocrmypdf-watcher
%_bindir/ocrmypdf-webservice
%_datadir/%name/
%python3_sitelibdir/%name/
%python3_sitelibdir/%name-%version.dist-info/
%_datadir/bash-completion/completions/ocrmypdf
%dir %_datadir/fish
%dir %_datadir/fish/vendor_completions.d
%_datadir/fish/vendor_completions.d/ocrmypdf.fish

%if_with docs
%files doc
%doc html
%doc LICENSE
%endif

%changelog
* Mon Dec 28 2026 Vitaly Lipatov <lav@altlinux.ru> 17.16.0-alt1
- new version 17.16.0
- install both web service files from examples.
- use the new ocrmypdf.watcher entry point.

* Wed Dec 16 2026 Vitaly Lipatov <lav@altlinux.ru> 17.15.1-alt1
- new version 17.15.1

* Mon Oct 12 2026 Vitaly Lipatov <lav@altlinux.ru> 17.13.0-alt1
- new version 17.13.0
- require pikepdf >= 10.15 (pikepdf.pdfa)

* Tue May 05 2026 Vitaly Lipatov <lav@altlinux.ru> 17.4.2-alt1
- new version 17.4.2

* Thu Mar 05 2026 Vitaly Lipatov <lav@altlinux.ru> 17.3.0-alt1
- new version 17.3.0 (ALT bug 58121)
- build with pi-heif

* Wed Mar 12 2025 Vitaly Lipatov <lav@altlinux.ru> 16.10.0-alt1
- new version 16.10.0 (with rpmrb script)

* Sun Dec 22 2024 Vitaly Lipatov <lav@altlinux.ru> 16.7.0-alt1
- initial build for ALT Sisyphus
