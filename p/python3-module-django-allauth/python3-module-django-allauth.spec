%define _unpackaged_files_terminate_build 1
%define pypi_name django-allauth
%define mod_name allauth

%def_with check

Name: python3-module-%pypi_name
Version: 65.23.4
Release: alt1
Summary: Integrated set of Django applications for account authentication
License: MIT
Group: Development/Python3
URL: https://allauth.org/
VCS: https://codeberg.org/allauth/django-allauth.git
BuildArch: noarch
Source: %name-%version.tar
Source1: %pyproject_deps_config_name

# manually manage dependencies
AutoReq: yes, nopython3
%py3_provides %pypi_name

%pyproject_runtimedeps_metadata
BuildRequires(pre): rpm-build-pyproject
%pyproject_builddeps_build
%if_with check
BuildRequires: python3-module-django-dbbackend-sqlite3
BuildRequires: python3-module-cryptography
#not packaged in Sisyphus
%add_pyproject_deps_check_filter django-ninja
%add_pyproject_deps_check_filter djlint
%add_pyproject_deps_check_filter pylsp-rope
%pyproject_builddeps_metadata_extra headless
%pyproject_builddeps_check
%endif

%description
Integrated set of Django applications addressing authentication,
registration, account management as well as 3rd party (social)
account authentication.

%prep
%setup
%pyproject_scm_init %version
%pyproject_deps_resync_build
%pyproject_deps_resync_metadata
%if_with check
%pyproject_deps_resync_check_pipreqfile requirements-dev.txt
%endif

%build
%pyproject_build

%install
%pyproject_install

# django-ninja is not packaged in Sisyphus. Use the account-only test settings
# to skip optional headless/socialaccount/idp/mfa tests that need unavailable
# dependencies (including the SAML xmlsec runtime).
%check
export DJANGO_SETTINGS_MODULE=tests.projects.account_only.settings
%pyproject_run_pytest -vra --ds=tests.projects.account_only.settings

%files
%doc README.*
%python3_sitelibdir/%mod_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Tue Dec 29 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 65.23.4-alt1
- New version (65.23.4).

* Fri Dec 25 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 65.23.3-alt1
- New version (65.23.3).

* Fri Dec 18 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 65.23.2-alt1
- New version (65.23.2).

* Mon Dec 07 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 65.23.1-alt1
- New version (65.23.1).

* Mon Nov 16 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 65.22.1-alt1
- New version (65.22.1).

* Tue Nov 10 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 65.21.1-alt1
- New version (65.21.1).

* Tue Oct 27 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 65.21.0-alt1
- New version (65.21.0).

* Wed Oct 21 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 65.20.1-alt1
- New version (65.20.1).

* Sat Oct 03 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 65.19.7-alt1
- New version (65.19.7).

* Tue Sep 29 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 65.19.5-alt1
- New version (65.19.5).

* Mon Sep 21 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 65.19.4-alt1
- Initial build for ALT.
