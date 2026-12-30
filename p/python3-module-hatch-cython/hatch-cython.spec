#Unpackaged files in buildroot should terminate build
%define _unpackaged_files_terminate_build 1

%define modulename hatch-cython
%def_with check

Name: python3-module-%modulename
Version: 0.6.0
Release: alt2

Summary: Cython build hooks for hatch
Group: Development/Python3
License: MIT

URL: https://pypi.org/project/hatch-cython/
VCS: https://github.com/joshua-auchincloss/hatch-cython

Source: %name-%version.tar
BuildArch: noarch

BuildRequires(pre): rpm-macros-python3
Buildrequires: rpm-build-python3
Buildrequires: python3-module-hatchling

%if_with check
BuildRequires: python3-module-Cython
BuildRequires: python3-module-toml
BuildRequires: python3-module-numpy
BuildRequires: libnumpy-py3-devel
BuildRequires: pytest3
BuildRequires: gcc-c++
BuildRequires: libgomp-devel
%endif

%description
%summary.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%check
# Issue: https://github.com/joshua-auchincloss/hatch-cython/issues/85
%pyproject_run -- python3 -m pytest tests/ \
			-v -k "not (test_config.py and test_config_parser)"

%files
%doc README.md LICENSE.txt
%python3_sitelibdir_noarch/hatch_cython
%python3_sitelibdir_noarch/%{pyproject_distinfo %modulename}

%changelog
* Wed Dec 30 2026 Anton Midyukov <antohami@altlinux.org> 0.6.0-alt2
- Replace spec to altlinux subdirectory.

* Fri Nov 20 2026 Polina Poidenko <polipoki@altlinux.org> 0.6.0-alt1
- Initial build for Sisyphus.
