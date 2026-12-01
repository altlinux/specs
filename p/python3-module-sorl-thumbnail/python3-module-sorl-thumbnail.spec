%define pypi_name sorl-thumbnail
%define mod_name sorl

# Disabled due to an improper configuration error when tested against django
%def_without check

Name:    python3-module-%pypi_name
Version: 13.5.0
Release: alt1

Summary: Thumbnails for Django
License: BSD-3-Clause
Group:   Development/Python3
URL:     https://github.com/jazzband/sorl-thumbnail

BuildRequires(pre): rpm-build-python3
BuildRequires: python3-module-setuptools_scm python3-module-wheel
# Deprecated
%add_python3_req_skip boto
%add_python3_req_skip boto.dynamodb2.table
%add_python3_req_skip wand

%if_with check
BuildRequires: python3-module-django
BuildRequires: python3-module-Pillow
%endif

BuildArch: noarch

Source: %pypi_name-%version.tar

%description
%summary.

%prep
%setup -n %pypi_name-%version

%build
export SETUPTOOLS_SCM_PRETEND_VERSION=%version
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run_unittest

%files
%doc *.rst
%python3_sitelibdir/%mod_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Thu Nov 26 2026 Alexander Burmatov <thatman@altlinux.org> 13.5.0-alt1
- New 13.5.0 version.

* Thu Oct 29 2026 Alexander Burmatov <thatman@altlinux.org> 13.4.0-alt1
- New 13.4.0 version.

* Thu Aug 27 2026 Alexander Burmatov <thatman@altlinux.org> 13.1.0-alt1
- New 13.1.0 version.

* Wed Feb 04 2026 Alexander Burmatov <thatman@altlinux.org> 13.0.0-alt1
- New 13.0.0 version.

* Thu Oct 16 2025 Alexander Burmatov <thatman@altlinux.org> 12.11.0-alt2
- Fix version.

* Wed Sep 03 2025 Alexander Burmatov <thatman@altlinux.org> 12.11.0-alt1
- Initial build for Sisyphus.
