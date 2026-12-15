%define modulename dask

Name: python3-module-dask
Version: 2026.11.0
Release: alt1

Summary: Parallel PyData with Task Scheduling

Url: https://github.com/dask/dask/
License: MIT
Group: Development/Python3

Packager: Vitaly Lipatov <lav@altlinux.ru>

Source: %name-%version.tar

BuildRequires: rpm-build-python3
BuildRequires: python3-module-setuptools python3-module-wheel
BuildRequires: python3-module-setuptools-scm

BuildArch: noarch

%add_python3_req_skip distributed distributed.client distributed.diagnostics.plugin distributed.protocol distributed.protocol.pickle distributed.shuffle distributed.shuffle._arrow distributed.shuffle._core distributed.shuffle._merge distributed.shuffle._shuffle distributed.utils distributed.utils_test distributed.worker
%add_python3_req_skip fsspec fsspec.compression fsspec.core fsspec.implementations.local fsspec.utils
%add_python3_req_skip partd pyarrow pyarrow.parquet s3fs tlz.curried tlz.functoolz skimage.io

%description
Dask is a flexible parallel computing library for analytics.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%files
%_bindir/dask
%python3_sitelibdir/%modulename/
%python3_sitelibdir/%{pyproject_distinfo %modulename}/

%changelog
* Tue Dec 15 2026 Vitaly Lipatov <lav@altlinux.ru> 2026.11.0-alt1
- new version 2026.11.0
- fixes:
  + CVE-2026-95897: fix Dask Loader deserialization in from_npy_stack.

* Tue Oct 06 2026 Vitaly Lipatov <lav@altlinux.ru> 2026.8.0-alt1
- new version 2026.8.0

* Fri Jul 17 2026 Vitaly Lipatov <lav@altlinux.ru> 2026.7.1-alt1
- new version 2026.7.1

* Wed Mar 11 2026 Vitaly Lipatov <lav@altlinux.ru> 2026.1.2-alt1
- new version 2026.1.2
- switch to pyproject build with setuptools-scm
- remove obsolete patches (applied upstream)

* Wed Sep 03 2025 Grigory Ustinov <grenka@altlinux.org> 2021.12.0-alt2.1
- NMU: Remove tests from the package (Closes: #55804).

* Mon Aug 11 2025 Aleksandr A. Voyt <sobue@altlinux.org> 2021.12.0-alt2
- NMU: Apply upstream fix for removing deprecated numpy.compat

* Fri Aug 08 2025 Alexander Danilov <admsasha@altlinux.org> 2021.12.0-alt1
- new version 2021.12.0.

* Mon Jul 07 2025 Ivan A. Melnikov <iv@altlinux.org> 2021.7.2-alt3
- NMU: Apply upstream fix for working with fresh numpy.

* Thu Jan 25 2024 Grigory Ustinov <grenka@altlinux.org> 2021.7.2-alt2
- Fixed FTBFS.

* Sun Aug 15 2021 Vitaly Lipatov <lav@altlinux.ru> 2021.7.2-alt1
- new version 2021.7.2 (with rpmrb script)

* Tue Jul 06 2021 Vitaly Lipatov <lav@altlinux.ru> 2021.6.1-alt1
- new version 2021.6.1 (with rpmrb script)

* Mon Jun 07 2021 Vitaly Lipatov <lav@altlinux.ru> 2021.5.0-alt1
- new version 2021.5.0 (with rpmrb script)

* Mon Apr 19 2021 Vitaly Lipatov <lav@altlinux.ru> 2021.4.0-alt1
- new version 2021.4.0 (with rpmrb script)

* Tue Apr 06 2021 Vitaly Lipatov <lav@altlinux.ru> 2021.3.0-alt1
- new version 2021.3.0 (with rpmrb script)

* Sun Nov 08 2020 Vitaly Lipatov <lav@altlinux.ru> 2.30.0-alt2
- don't pack tests

* Wed Nov 04 2020 Vitaly Lipatov <lav@altlinux.ru> 2.30.0-alt1
- new version 2.30.0 (with rpmrb script)

* Wed Nov 04 2020 Vitaly Lipatov <lav@altlinux.ru> 2.25.0-alt1
- new version 2.25.0 (with rpmrb script)

* Wed Feb 05 2020 Vitaly Lipatov <lav@altlinux.ru> 2.10.1-alt1
- initial build for ALT Sisyphus
