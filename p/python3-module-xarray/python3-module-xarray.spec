%define oname xarray

Name: python3-module-xarray
Version: 2026.9.0
Release: alt1

License: Apache-2.0
Group: Development/Python
Url: https://github.com/pydata/xarray

Summary: N-D labeled arrays and datasets in Python

Packager: Vitaly Lipatov <lav@altlinux.ru>

# Source-url: %__pypi_url %oname
Source: %name-%version.tar

BuildArch: noarch

BuildRequires(pre): rpm-build-python3 rpm-build-intro
BuildRequires: python3-module-setuptools python3-module-wheel python3-module-setuptools_scm

%if_disabled check
%else
BuildRequires: python3-module-certifi
BuildRequires: pytest3 python3-module-hypothesis python3-module-cloudpickle
BuildRequires: python3-module-scipy python3-module-dask python3-module-cftime
BuildRequires: python3-module-netCDF4 python3-module-h5netcdf python3-module-zarr
BuildRequires: python3-module-pint python3-module-sparse python3-module-toolz
BuildRequires: python3-module-pytest-asyncio python3-module-pytz python3-module-contourpy
%endif

%add_python3_req_skip dask.distributed distributed.client distributed.utils_test

%description
N-D labeled arrays and datasets in Python.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install
%python3_prune

%check
# addopts in pyproject.toml needs pytest-mypy-plugins, which we do not use;
# network tests need internet access
# arch macros do not work in a noarch package, so check the build host at run time
# 32-bit: upstream tests assume 64-bit default int (int32 breaks netCDF classic,
# pyarrow schema, repr sizes, OverflowError in cftime asi8); Debian skips tests on 32-bit too
# aarch64: test_interpolate_nd (scipy interpn slinear/cubic) gives slightly different values
desel=
[ "$(uname -m)" = aarch64 ] && desel="--deselect xarray/tests/test_interp.py::test_interpolate_nd"
if [ "$(getconf LONG_BIT)" = 32 ] ; then
    echo "SKIP tests on 32-bit"
else
    pytest3 -o addopts="" -m "not network and not slow_hypothesis" -p no:cacheprovider $desel xarray/tests
fi

%files
%python3_sitelibdir/%oname/
%python3_sitelibdir/%{pyproject_distinfo %oname}

%changelog
* Thu Oct 15 2026 Vitaly Lipatov <lav@altlinux.ru> 2026.9.0-alt1
- new version 2026.9.0
- enable tests (%%check)
- added BuildRequires: pytest3 (for tests)
- added BuildRequires: python3-module-hypothesis (for tests)
- added BuildRequires: python3-module-cloudpickle (for tests)
- added BuildRequires: python3-module-scipy (for tests)
- added BuildRequires: python3-module-dask (for tests)
- added BuildRequires: python3-module-cftime (for tests)
- added BuildRequires: python3-module-netCDF4 (for tests)
- added BuildRequires: python3-module-h5netcdf (for tests)
- added BuildRequires: python3-module-zarr (for tests)
- added BuildRequires: python3-module-pint (for tests)
- added BuildRequires: python3-module-sparse (for tests)
- added BuildRequires: python3-module-toolz (for tests)
- added BuildRequires: python3-module-pytest-asyncio (for tests)
- added BuildRequires: python3-module-pytz (for tests)
- added BuildRequires: python3-module-contourpy (for tests)
- added BuildRequires: python3-module-certifi (for tests)
- removed BuildRequires: python3-module-flaky (not in Sisyphus)
- removed BuildRequires: python3-module-rasterio (not in Sisyphus)
- skip tests on 32-bit (they assume 64-bit int)
- skip test_interpolate_nd on aarch64
* Fri Jul 17 2026 Vitaly Lipatov <lav@altlinux.ru> 2026.7.0-alt1
- new version 2026.7.0
- switch to pyproject build
- change license to Apache-2.0

* Tue Mar 10 2026 Vitaly Lipatov <lav@altlinux.ru> 2026.2.0-alt1
- new version 2026.2.0

* Wed Mar 19 2025 Vitaly Lipatov <lav@altlinux.ru> 2025.1.1-alt1
- new version 2025.1.1 (with rpmrb script)

* Sat Jul 29 2023 Vitaly Lipatov <lav@altlinux.ru> 2023.7.0-alt1
- new version 2023.7.0 (with rpmrb script)

* Mon Mar 13 2023 Vitaly Lipatov <lav@altlinux.ru> 2023.2.0-alt1
- new version 2023.2.0 (with rpmrb script)

* Sat Aug 27 2022 Vitaly Lipatov <lav@altlinux.ru> 2022.6.0-alt1
- new version 2022.6.0 (with rpmrb script)

* Tue Apr 05 2022 Vitaly Lipatov <lav@altlinux.ru> 2022.3.0-alt1
- new version 2022.3.0 (with rpmrb script)

* Thu Aug 26 2021 Vitaly Lipatov <lav@altlinux.ru> 0.19.0-alt1
- new version 0.19.0 (with rpmrb script)

* Tue Aug 17 2021 Vitaly Lipatov <lav@altlinux.ru> 0.18.2-alt2
- don't pack tests

* Tue Jun 08 2021 Vitaly Lipatov <lav@altlinux.ru> 0.18.2-alt1
- new version 0.18.2 (with rpmrb script)

* Tue Apr 06 2021 Vitaly Lipatov <lav@altlinux.ru> 0.17.0-alt1
- new version 0.17.0 (with rpmrb script)

* Fri Jan 22 2021 Vitaly Lipatov <lav@altlinux.ru> 0.16.2-alt1
- new version 0.16.2 (with rpmrb script)

* Wed Nov 04 2020 Vitaly Lipatov <lav@altlinux.ru> 0.16.1-alt1
- new version 0.16.1 (with rpmrb script)

* Tue Feb 04 2020 Vitaly Lipatov <lav@altlinux.ru> 0.15.0-alt1
- initial build for ALT Sisyphus
