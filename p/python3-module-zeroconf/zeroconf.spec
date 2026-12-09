Name: python3-module-zeroconf
Version: 0.154.1
Release: alt1
Epoch: 1

Summary: Python Multicast DNS Service Discovery Library
License: LGPLv2
Group: Development/Python
URL: https://pypi.org/project/zeroconf
VCS: https://github.com/jstasiak/python-zeroconf

Source0: %name-%version.tar
Source1: pyproject_deps.json

BuildRequires(pre): rpm-build-pyproject
%pyproject_builddeps_build
%pyproject_builddeps_metadata
%pyproject_builddeps_check

%python3_set_limited_api 3.12

%description
%summary

%prep
%setup
%pyproject_deps_resync_build
%pyproject_deps_resync_metadata
%pyproject_deps_resync_check_poetry dev

%build
%pyproject_build

%install
%pyproject_install

%check
export SKIP_IPV6=1
%pyproject_run_pytest -o=addopts=

%files
%python3_sitelibdir/zeroconf
%python3_sitelibdir/zeroconf-%version.dist-info

%changelog
* Wed Dec 09 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 1:0.154.1-alt1
- 0.154.1 released

* Mon Nov 09 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 1:0.154.0-alt1
- 0.154.0 released

* Mon Nov 02 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 1:0.153.0-alt1
- 0.153.0 released

* Tue Oct 06 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 1:0.151.5-alt1
- 0.151.5 released

* Tue Sep 01 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 1:0.151.3-alt1
- 0.151.3 released

* Thu Jun 25 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 1:0.150.0-alt1
- 0.150.0 released

* Fri May 22 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 1:0.149.16-alt1
- 0.149.16 released

* Thu May 21 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 1:0.149.15-alt1
- 0.149.15 released

* Mon Mar 30 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 1.0.0-alt2
- revert unsolicited packaging changes

* Wed Mar 25 2026 Grigory Ustinov <grenka@altlinux.org> 1.0.0-alt1.1
- Demodernized packaging.

* Wed Oct 08 2025 Sergey Bolshakov <sbolshakov@altlinux.org> 1.0.0-alt1
- 1.0.0 released

* Tue Jan 14 2025 Sergey Bolshakov <sbolshakov@altlinux.org> 0.139.0-alt1
- 0.139.0 released

* Fri Nov 08 2024 Sergey Bolshakov <sbolshakov@altlinux.org> 0.136.0-alt1
- 0.136.0 released

* Thu Sep 05 2024 Sergey Bolshakov <sbolshakov@altlinux.org> 0.133.0-alt1
- 0.133.0 released

* Thu May 02 2024 Sergey Bolshakov <sbolshakov@altlinux.org> 0.132.2-alt1
- 0.132.2 released

* Fri Jan 19 2024 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.131.0-alt1
- 0.131.0 released

* Fri Nov 03 2023 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.119.0-alt1
- 0.119.0 released

* Fri Jul 07 2023 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.70.0-alt1
- 0.70.0 released

* Wed May 03 2023 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.60.0-alt1
- 0.60.0 released

* Mon Mar 06 2023 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.47.3-alt1
- 0.43.1 released

* Mon Jan 23 2023 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.47.1-alt1
- 0.47.1 released

* Mon Nov 07 2022 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.39.4-alt1
- 0.39.4 released

* Wed Sep 14 2022 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.39.1-alt1
- 0.39.1 released

* Fri Jul 15 2022 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.38.7-alt1
- 0.38.7 released

* Tue May 17 2022 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.38.6-alt1
- 0.38.6 released

* Tue Mar 29 2022 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.38.4-alt1
- 0.38.4 released

* Wed Feb 09 2022 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.38.3-alt1
- 0.38.3 released

* Tue Oct 12 2021 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.36.8-alt1
- 0.36.8 released

* Mon Oct 04 2021 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.36.7-alt1
- 0.36.7 released

* Fri Aug 06 2021 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.33.3-alt1
- 0.33.3

* Mon Jun 21 2021 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.31.0-alt1
- 0.31.0 released

* Fri Apr 09 2021 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.29.0-alt2
- exclude tests

* Thu Apr 08 2021 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.29.0-alt1
- 0.29.0 released

* Fri Jan 29 2021 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.28.8-alt1
- 0.28.8 released

* Tue Nov 03 2020 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.28.6-alt1
- 0.28.6 released

* Mon Sep 21 2020 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.28.5-alt1
- 0.28.5 released

* Tue Aug 18 2020 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.28.0-alt1
- 0.28.0 released

* Tue Jul 07 2020 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.27.1-alt1
- 0.27.1 released

* Mon Jan 13 2020 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.24.4-alt1
- 0.24.4 released

* Thu Nov 28 2019 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.23.0-alt1
- 0.23.0 released

* Thu May 10 2018 Aleksei Nikiforov <darktemplar@altlinux.org> 0.19.1-alt2
- Rebuilt to regenerate dependencies.

* Fri Oct 20 2017 Anton Midyukov <antohami@altlinux.org> 0.19.1-alt1
- new version 0.19.1

* Mon Sep 19 2016 Anton Midyukov <antohami@altlinux.org> 0.17.6-alt1
- Initial build for Alt Linux Sisiphus.
