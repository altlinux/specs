# error in help2man
%def_disable manpages

Name: linstor-client
Summary: Linstor Client
Version: 1.30.2
Release: alt1
Group: Development/Python3
License: GPLv3
URL: https://github.com/LINBIT/linstor-client
Source: http://www.linbit.com/downloads/linstor/linstor-client-%version.tar.gz
BuildArch: noarch
BuildRequires(pre): rpm-build-python3
BuildRequires: python3(setuptools)
BuildRequires: python3(wheel)
BuildRequires: python3-module-linstor >= 1.21.0
%{?_enable_manpages:BuildRequires: help2man xsltproc docbook-style-xsl}

%add_python3_req_skip linstor_client.commands.utils.skip_disk_utils

%description
User space client to ease DRBD9 resource management.
Linstor, developed by LINBIT, is a software that manages DRBD replicated LVM/ZFS volumes
across a group of machines. It maintains DRBD configuration on the participating machines.
It creates/deletes the backing LVM/ZFS volumes.
It automatically places the backing LVM/ZFS volumes among the participating machines.

%prep
%setup -n %name-%version

%build
%if_enabled manpages
python3 setup.py build_man
%endif
%pyproject_build

%install
%pyproject_install

%files
%doc README.md
%_bindir/*
%python3_sitelibdir/*
%if_enabled manpages
%_man8dir/*
%endif

%changelog
* Wed Dec 23 2026 Andrew A. Vasilyev <andy@altlinux.org> 1.30.2-alt1
- 1.30.2

* Thu Sep 10 2026 Andrew A. Vasilyev <andy@altlinux.org> 1.29.1-alt1
- 1.29.1

* Mon Jul 06 2026 Andrew A. Vasilyev <andy@altlinux.org> 1.28.1-alt1
- 1.28.1

* Thu Dec 11 2025 Andrew A. Vasilyev <andy@altlinux.org> 1.27.1-alt1
- 1.27.1

* Wed Nov 26 2025 Andrew A. Vasilyev <andy@altlinux.org> 1.27.0-alt1
- 1.27.0

* Thu Apr 10 2025 Andrew A. Vasilyev <andy@altlinux.org> 1.25.4-alt1
- 1.25.4

* Tue Dec 17 2024 Andrew A. Vasilyev <andy@altlinux.org> 1.24.0-alt1
- 1.24.0

* Sat Sep 28 2024 Andrew A. Vasilyev <andy@altlinux.org> 1.23.2-alt1
- 1.23.2

* Wed Sep 25 2024 Andrew A. Vasilyev <andy@altlinux.org> 1.23.1-alt1
- 1.23.1

* Thu Jul 11 2024 Andrew A. Vasilyev <andy@altlinux.org> 1.23.0-alt1
- 1.23.0

* Thu Apr 04 2024 Andrew A. Vasilyev <andy@altlinux.org> 1.22.0-alt1
- 1.22.0

* Thu Feb 22 2024 Andrew A. Vasilyev <andy@altlinux.org> 1.21.1-alt1
- 1.21.1

* Mon Jan 29 2024 Andrew A. Vasilyev <andy@altlinux.org> 1.21.0-alt1
- 1.21.0

* Wed Oct 25 2023 Andrew A. Vasilyev <andy@altlinux.org> 1.20.1-alt1
- 1.20.1

* Mon Aug 14 2023 Andrew A. Vasilyev <andy@altlinux.org> 1.19.0-alt1
- 1.19.0
- migrate to pyproject

* Wed Apr 19 2023 Andrew A. Vasilyev <andy@altlinux.org> 1.18.0-alt1
- 1.18.0

* Tue Mar 14 2023 Andrew A. Vasilyev <andy@altlinux.org> 1.17.0-alt1
- 1.17.0

* Tue Dec 13 2022 Andrew A. Vasilyev <andy@altlinux.org> 1.16.0-alt1
- 1.16.0

* Mon Oct 31 2022 Andrew A. Vasilyev <andy@altlinux.org> 1.15.1-alt1
- 1.15.1

* Thu Nov 11 2021 Alexey Shabalin <shaba@altlinux.org> 1.10.2-alt1
- 1.10.2

* Sun Nov 15 2020 Alexey Shabalin <shaba@altlinux.org> 1.4.1-alt1
- 1.4.1

* Sat Jun 29 2019 Alexey Shabalin <shaba@altlinux.org> 1.1.2-alt1
- Initial build for ALT
