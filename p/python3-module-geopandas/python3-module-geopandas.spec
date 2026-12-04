%define pypi_name geopandas

%ifarch i586
%def_without check
%else
%def_with check
%endif

Name: python3-module-%pypi_name
Version: 1.2.1
Release: alt1

Summary: Python tools for geographic data
License: BSD-3-Clause
Group: Development/Python3
Url: https://pypi.org/project/geopandas
Vcs: https://github.com/geopandas/geopandas

BuildArch: noarch

Source: %pypi_name-%version.tar
Patch: geopandas-1.2.0-fix-geos3.15-tests.patch

BuildRequires(pre): rpm-build-python3
BuildRequires: python3-module-hatchling
BuildRequires: python3-module-hatch-vcs
%if_with check
BuildRequires: python3-module-pytest
BuildRequires: python3-module-numpy
BuildRequires: python3-module-pandas
BuildRequires: python3-module-pandas-tests
BuildRequires: python3-module-shapely
BuildRequires: python3-module-fiona
BuildRequires: python3-module-rtree
BuildRequires: python3-module-fsspec
BuildRequires: python3-module-geopy
BuildRequires: python3-module-sqlalchemy
BuildRequires: python3-module-scipy
BuildRequires: python3-module-pyproj
BuildRequires: proj
BuildRequires: python3-module-matplotlib
BuildRequires: python3-module-psycopg2
BuildRequires: python3-module-pyarrow
BuildRequires: python3-module-mapclassify
%endif

%description
%summary.

%package tests
Summary: Tests for geopandas
Group: Development/Python3
Requires: %name = %EVR

%description tests
%summary.

This package contains tests for geopandas.

%prep
%setup -n %pypi_name-%version
%patch -p1

sed -i 's/^dynamic = \["version"\]$/version = "%version"/' pyproject.toml

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run_pytest -rsE -m 'not web' -k " \
not test_predicates_vector_scalar[geom_almost_equals-args10] \
and not test_predicates_vector_vector[geom_almost_equals-args10] \
and not test_read_parquet_from_https" \
--ignore=geopandas/io/tests/test_file.py \
--ignore=geopandas/tests/test_plotting.py

%files
%doc README.*
%python3_sitelibdir/%pypi_name/
%python3_sitelibdir/%pypi_name-%version.dist-info
%exclude %python3_sitelibdir/%pypi_name/tests
%exclude %python3_sitelibdir/%pypi_name/*/tests
%exclude %python3_sitelibdir/%pypi_name/conftest.py

%files tests
%python3_sitelibdir/%pypi_name/tests
%python3_sitelibdir/%pypi_name/*/tests
%python3_sitelibdir/%pypi_name/conftest.py

%changelog
* Fri Dec 04 2026 Anton Vyatkin <toni@altlinux.org> 1.2.1-alt1
- New version 1.2.1.

* Sat Oct 24 2026 Anton Vyatkin <toni@altlinux.org> 1.2.0-alt1
- New version 1.2.0.

* Mon Jun 29 2026 Nikita Panov <nexxy@altlinux.org> 1.1.4-alt1
- New version 1.1.4.

* Tue Mar 17 2026 Nikita Panov <nexxy@altlinux.org> 1.1.3-alt1
- New version 1.1.3.

* Sun Feb 01 2026 Nikita Panov <nexxy@altlinux.org> 1.1.2-alt1
- New version 1.1.2.

* Thu Oct 30 2025 Nikita Panov <nexxy@altlinux.org> 1.1.1-alt3
- Improve tests (Closes: #54183).

* Sat Oct 18 2025 Anton Vyatkin <toni@altlinux.org> 1.1.1-alt2
- Fixed FTBFS.

* Mon Jun 30 2025 Anton Vyatkin <toni@altlinux.org> 1.1.1-alt1
- New version 1.1.1.

* Mon Jun 02 2025 Anton Vyatkin <toni@altlinux.org> 1.1.0-alt1
- New version 1.1.0.

* Sat May 03 2025 Anton Vyatkin <toni@altlinux.org> 1.0.1-alt1
- Initial build for Sisyphus.
