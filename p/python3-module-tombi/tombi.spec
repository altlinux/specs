%define _unpackaged_files_terminate_build 1
# https://github.com/briansmith/ring/discussions/2753
%{?optflags_lto:%global optflags_lto %optflags_lto -ffat-lto-objects}
%define pypi_name tombi
%define mod_name %pypi_name

%def_with check

Name: python3-module-%pypi_name
Version: 1.11.3
Release: alt2
Summary: TOML Toolkit
License: MIT
Group: Development/Python3
Url: https://pypi.org/project/tombi
Vcs: https://github.com/tombi-toml/tombi
Source: %name-%version.tar
Source2: vendor_rust.tar
Patch: %name-%version-alt.patch
Requires: %pypi_name
# not packaged
%pyproject_configure_with_check_filter 'pytest-stub$'
%pyproject_configure_pypi_package
BuildRequires(pre): rpm-build-pyproject >= 0.3.0

%description
%summary.

%package -n %pypi_name
Summary: %summary
Group: Development/Python3

%description -n %pypi_name
%summary.

%prep
%setup -a2
cat < vendor_cargoconf.toml >> .cargo/config.toml
%autopatch -p1
# upstream uses GHA to set version based on git tag
sed -i 's/@VERSION@/%version/' python/tombi/pyproject.toml Cargo.toml
# tests deps live in the repo root
cat pyproject.toml >> python/tombi/pyproject.toml
pushd python/tombi
%pyproject_setup_deps
popd

%build
pushd python/tombi
export CARGO_TERM_VERBOSE=true
export RUSTFLAGS="${RUSTFLAGS} -g"
export CARGO_PROFILE_RELEASE_STRIP='none'
%pyproject_build

%install
pushd python/tombi
%pyproject_install

%check
pushd python/tombi
%pyproject_run_pytest -vra

%files
%python3_sitelibdir/%mod_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}

%files -n %pypi_name
%_bindir/tombi

%changelog
* Mon Nov 23 2026 Stanislav Levin <slev@altlinux.org> 1.11.3-alt2
- Resynced deps to get Python requirement.

* Tue Nov 17 2026 Stanislav Levin <slev@altlinux.org> 1.11.3-alt1
- 1.11.2 -> 1.11.3

* Fri Nov 13 2026 Stanislav Levin <slev@altlinux.org> 1.11.2-alt1
- 1.9.8 -> 1.11.2

* Fri Oct 30 2026 Stanislav Levin <slev@altlinux.org> 1.9.8-alt1
- 1.9.6 -> 1.9.8

* Mon Oct 26 2026 Stanislav Levin <slev@altlinux.org> 1.9.6-alt1
- 1.9.0 -> 1.9.6

* Fri Oct 23 2026 Stanislav Levin <slev@altlinux.org> 1.9.0-alt1
- 1.8.9 -> 1.9.0

* Tue Oct 20 2026 Stanislav Levin <slev@altlinux.org> 1.8.9-alt1
- 1.8.5 -> 1.8.9

* Fri Oct 16 2026 Stanislav Levin <slev@altlinux.org> 1.8.5-alt1
- 1.8.4 -> 1.8.5

* Thu Oct 15 2026 Stanislav Levin <slev@altlinux.org> 1.8.4-alt1
- 1.7.3 -> 1.8.4

* Wed Oct 07 2026 Stanislav Levin <slev@altlinux.org> 1.7.3-alt1
- 1.7.2 -> 1.7.3

* Mon Oct 05 2026 Stanislav Levin <slev@altlinux.org> 1.7.2-alt1
- 1.7.0 -> 1.7.2

* Fri Oct 02 2026 Stanislav Levin <slev@altlinux.org> 1.7.0-alt1
- 1.5.4 -> 1.7.0

* Thu Sep 10 2026 Stanislav Levin <slev@altlinux.org> 1.5.4-alt1
- 1.5.2 -> 1.5.4

* Mon Sep 07 2026 Stanislav Levin <slev@altlinux.org> 1.5.2-alt1
- 1.5.1 -> 1.5.2

* Fri Sep 04 2026 Stanislav Levin <slev@altlinux.org> 1.5.1-alt1
- 1.5.0 -> 1.5.1

* Mon Aug 31 2026 Stanislav Levin <slev@altlinux.org> 1.5.0-alt1
- 1.4.1 -> 1.5.0

* Mon Aug 24 2026 Stanislav Levin <slev@altlinux.org> 1.4.1-alt1
- 1.2.4 -> 1.4.1

* Thu Jul 30 2026 Stanislav Levin <slev@altlinux.org> 1.2.4-alt1
- 1.2.0 -> 1.2.4

* Mon Jul 06 2026 Stanislav Levin <slev@altlinux.org> 1.2.0-alt1
- 1.1.7 -> 1.2.0

* Thu Jul 02 2026 Stanislav Levin <slev@altlinux.org> 1.1.7-alt1
- 1.1.6 -> 1.1.7

* Mon Jun 29 2026 Stanislav Levin <slev@altlinux.org> 1.1.6-alt1
- 1.1.5 -> 1.1.6

* Tue Jun 23 2026 Stanislav Levin <slev@altlinux.org> 1.1.5-alt1
- 1.1.4 -> 1.1.5

* Mon Jun 22 2026 Stanislav Levin <slev@altlinux.org> 1.1.4-alt1
- 1.1.3 -> 1.1.4

* Thu Jun 11 2026 Stanislav Levin <slev@altlinux.org> 1.1.3-alt1
- 1.1.2 -> 1.1.3

* Mon Jun 08 2026 Stanislav Levin <slev@altlinux.org> 1.1.2-alt1
- 1.1.1 -> 1.1.2

* Fri May 29 2026 Stanislav Levin <slev@altlinux.org> 1.1.1-alt1
- 1.0.0 -> 1.1.1

* Mon May 25 2026 Stanislav Levin <slev@altlinux.org> 1.0.0-alt1
- updated from 0.11.5 to 1.0.0

* Mon May 18 2026 Stanislav Levin <slev@altlinux.org> 0.11.5-alt1
- 0.11.4 -> 0.11.5.

* Thu May 14 2026 Stanislav Levin <slev@altlinux.org> 0.11.4-alt1
- Initial build for sisyphus.
