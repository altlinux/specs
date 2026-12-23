%define _unpackaged_files_terminate_build 1
%define module_name aiowebostv

Name: python3-module-%module_name
Version: 2.0.3
Release: alt1
Summary: Python library to control LG webOS based TV devices
License: Apache-2.0
Group: Development/Python3
URL: https://pypi.org/project/aiowebostv
VCS: https://github.com/home-assistant-libs/aiowebostv

Source: %name-%version.tar

BuildArch: noarch

BuildRequires(pre): rpm-macros-python3
BuildRequires: rpm-build-python3
BuildRequires: python3-module-setuptools

%description
%summary.

%prep
%setup
sed -i '/version/s/0.0.0/%version/' pyproject.toml

%build
%pyproject_build

%install
%pyproject_install

%files
%python3_sitelibdir/%module_name
%python3_sitelibdir/%{pyproject_distinfo %module_name}

%changelog
* Wed Dec 23 2026 Alexander Makeenkov <amakeenk@altlinux.org> 2.0.3-alt1
- Updated to version 2.0.3.

* Wed Nov 04 2026 Alexander Makeenkov <amakeenk@altlinux.org> 1.0.0-alt1
- Updated to version 1.0.0.

* Fri Sep 04 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.10.0-alt1
- Updated to version 0.10.0.

* Sat Aug 08 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.9.1-alt1
- Updated to version 0.9.1.

* Thu Jul 30 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.8.0-alt1
- Updated to version 0.8.0.

* Sat Nov 08 2025 Alexander Makeenkov <amakeenk@altlinux.org> 0.7.5-alt1
- Updated to version 0.7.5.

* Mon Dec 30 2024 Alexander Makeenkov <amakeenk@altlinux.org> 0.4.2-alt1
- Updated to version 0.4.2.

* Fri Apr 19 2024 Alexander Makeenkov <amakeenk@altlinux.org> 0.4.0-alt1
- Updated to version 0.4.0.

* Sat Feb 10 2024 Alexander Makeenkov <amakeenk@altlinux.org> 0.3.3-alt1
- Initial build for ALT.
