%define _unpackaged_files_terminate_build 1
%def_with check

Name: mackup
Version: 0.12.0
Release: alt1
Summary: Keep your application settings in sync
License: GPL-3.0
Group: Other
Url: https://pypi.org/project/mackup
VCS: https://github.com/lra/mackup

Source: %name-%version.tar

BuildArch: noarch

BuildRequires(pre): rpm-build-python3
BuildRequires: python3-module-hatchling
Requires: python3-module-%name

%if_with check
BuildRequires: python3-module-docopt
BuildRequires: python3-module-pytest
BuildRequires: python3-modules-sqlite3
BuildRequires: /proc
%endif

%description
What does it do:
- Back ups your application settings in a safe directory (e.g. Dropbox)
- Syncs your application settings among all your workstations
- Restores your configuration on any fresh install in one command line
By only tracking pure configuration files, it keeps the crap out of your
freshly new installed workstation (no cache, temporary and locally specificfiles
are transfered). Mackup makes setting up the environment easy and simple, saving
time for your family, great ideas, and all the cool stuff you like.

%package -n python3-module-%name
Summary: Keep your application settings in sync
Group: Other
BuildArch: noarch

%description -n python3-module-%name
This package contains python module for %name

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run_pytest

%files
%_bindir/%name
%doc LICENSE doc/README.md

%files -n python3-module-%name
%python3_sitelibdir/%name
%python3_sitelibdir/%{pyproject_distinfo %name}

%changelog
* Wed Dec 23 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.12.0-alt1
- Updated to version 0.12.0.

* Wed Sep 23 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.11.2-alt1
- Updated to version 0.11.2.

* Wed Jun 17 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.11.1-alt1
- Updated to version 0.11.1.

* Sun Jun 14 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.10.4-alt1
- Updated to version 0.10.4.

* Fri Jun 12 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.10.3-alt1
- Updated to version 0.10.3.

* Sun Feb 15 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.10.2-alt1
- Updated to version 0.10.2.

* Sat Jan 17 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.10.1-alt1
- Updated to version 0.10.1.

* Sat Nov 08 2025 Alexander Makeenkov <amakeenk@altlinux.org> 0.10.0-alt1
- Updated to version 0.10.0.

* Sat Nov 08 2025 Alexander Makeenkov <amakeenk@altlinux.org> 0.9.6-alt1
- Updated to version 0.9.6.

* Mon Dec 30 2024 Alexander Makeenkov <amakeenk@altlinux.org> 0.8.41-alt1
- Updated to version 0.8.41.
- Enabled check.

* Sat Jan 20 2024 Alexander Makeenkov <amakeenk@altlinux.org> 0.8.40-alt1
- Updated to version 0.8.40.

* Thu Apr 06 2023 Alexander Makeenkov <amakeenk@altlinux.org> 0.8.37-alt1
- Updated to version 0.8.37

* Fri Oct 07 2022 Alexander Makeenkov <amakeenk@altlinux.org> 0.8.35-alt1
- Updated to version 0.8.35

* Sat Jan 09 2021 Alexander Makeenkov <amakeenk@altlinux.org> 0.8.32-alt1
- Updated to version 0.8.32

* Sat Jun 06 2020 Alexander Makeenkov <amakeenk@altlinux.org> 0.8.29-alt1
- Updated to version 0.8.29

* Sat Feb 29 2020 Alexander Makeenkov <amakeenk@altlinux.org> 0.8.28-alt1
- New version

* Wed Aug 28 2019 Alexander Makeenkov <amakeenk@altlinux.org> 0.8.27-alt4
- use local cfg file instead global
- pack license and readme files

* Wed Aug 28 2019 Alexander Makeenkov <amakeenk@altlinux.org> 0.8.27-alt3
- use cp instead mv for mackup.cfg

* Tue Aug 27 2019 Alexander Makeenkov <amakeenk@altlinux.org> 0.8.27-alt2
- build python3-module-mackup package
- move mackup.cfg in /etc/mackup
- remove unnecessary build requires

* Mon Aug 26 2019 Alexander Makeenkov <amakeenk@altlinux.org> 0.8.27-alt1
- New version

* Wed Jul 31 2019 Alexander Makeenkov <amakeenk@altlinux.org> 0.8.26-alt1
- New version

* Sun Jul 21 2019 Alexander Makeenkov <amakeenk@altlinux.org> 0.8.25-alt3
- Minor spec fix

* Sun Jul 14 2019 Alexander Makeenkov <amakeenk@altlinux.org> 0.8.25-alt2
- Fixed replacing of mackup.cfg file

* Sun Jul 14 2019 Alexander Makeenkov <amakeenk@altlinux.org> 0.8.25-alt1
- New version

* Wed May 22 2019 Alexander Makeenkov <amakeenk@altlinux.org> 0.8.24-alt1
- New version

* Mon Mar 04 2019 Alexander Makeenkov <amakeenk@altlinux.org> 0.8.22-alt1
- Initial build for ALT

