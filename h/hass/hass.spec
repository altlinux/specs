Name: hass
Version: 2026.12.4
Release: alt2

Summary: Home automation platform
License: Apache-2.0
Group: System/Servers
URL: https://www.home-assistant.io/
VCS: https://github.com/home-assistant/core

Source0: %name-%version.tar
Source1: pyproject_deps.json

BuildArch: noarch
BuildRequires(pre): jq
BuildRequires(pre): rpm-build-pyproject
%pyproject_builddeps_build
%pyproject_builddeps_metadata

%package core
Summary: Home automation platform
Group: System/Servers
Requires: ffmpeg

Autoreqprov: yes, nopython3
%pyproject_runtimedeps_metadata
%pyproject_runtimedeps precious

%package -n python3-module-hass
Summary: Home automation platform
Group: Development/Python

Autoreqprov: yes, nopython3

%define desc \
Home Assistant is a home automation platform running on Python 3.\
It is able to track and control all devices at home and offer a platform \
for automating control.

%description %desc

%description core %desc
This package contains core modules only.

%description -n python3-module-hass %desc
This package contains most of Home Assistant modules.

%prep
%setup
%pyproject_deps_resync_build
%pyproject_deps_resync_metadata
sed -re 's,^,homeassistant/components/,; s,$,/manifest.json,' < precious |\
     xargs jq -rs '.[].requirements|arrays|.[]' |\
     sort -u > precious.txt
%pyproject_deps_resync precious pip_reqfile precious.txt
python3 -m script.translations develop --all

%build
%pyproject_build

%install
%pyproject_install
install -pm0644 -D hass.service %buildroot%_unitdir/hass.service
install -pm0644 -D hass.sysconfig %buildroot%_sysconfdir/sysconfig/hass
mkdir -p %buildroot%_localstatedir/hass

find %buildroot%python3_sitelibdir/homeassistant -type f -name manifest.json |\
     sed -re 's,^%buildroot(/.+)/manifest.json,\1,' |sort > all.files
sed -re 's,^,%python3_sitelibdir/homeassistant/components/,' < precious > core.files
cat all.files core.files |sort |uniq -u > rest.files
sed -re 's,^,%%exclude ,' < rest.files > core.files

%pre core
%_sbindir/groupadd -r -f _hass &> /dev/null
%_sbindir/useradd -r -g _hass -d %_localstatedir/hass -s /dev/null \
	-c 'Home Assistant' -n _hass &> /dev/null ||:

%files core -f core.files
%_sysconfdir/sysconfig/hass
%_unitdir/hass.service
%_bindir/hass

%python3_sitelibdir/homeassistant
%python3_sitelibdir/homeassistant-%version.dist-info

%dir %attr(0770,root,_hass) %_localstatedir/hass

%files -n python3-module-hass -f rest.files

%changelog
* Wed Dec 30 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 2026.12.4-alt2
- fixed missing voice_support component

* Tue Dec 29 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 2026.12.4-alt1
- 2026.12.4 released

* Mon Dec 21 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 2026.12.3-alt1
- 2026.12.3 released

* Fri Dec 11 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 2026.12.2-alt1
- 2026.12.2 released

* Wed Dec 09 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 2026.12.1-alt1
- 2026.12.1 released

* Thu Dec 03 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 2026.12.0-alt1
- 2026.12.0 released

* Tue Nov 24 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 2026.11.3-alt1
- 2026.11.3 released

* Tue Nov 17 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 2026.11.2-alt1
- 2026.11.2 released

* Tue Nov 10 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 2026.11.1-alt1
- 2026.11.1 released

* Thu Nov 05 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 2026.11.0-alt1
- 2026.11.0 released

* Tue Oct 27 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 2026.10.4-alt1
- 2026.10.4 released

* Tue Oct 20 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 2026.10.2-alt1
- 2026.10.2 released

* Thu Oct 08 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 2026.10.0-alt1
- 2026.10.0 released

* Tue Sep 01 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 2026.8.3-alt1
- 2026.8.3 released

* Thu Jul 23 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 2026.6.4-alt1
- 2026.6.4 released

* Thu Feb 05 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 2026.2.0-alt1
- 2026.2.0 released

* Mon Dec 22 2025 Sergey Bolshakov <sbolshakov@altlinux.org> 2025.12.4-alt1
- 2025.12.4 released

* Thu Dec 11 2025 Sergey Bolshakov <sbolshakov@altlinux.org> 2025.12.2-alt1
- 2025.12.2 released

* Fri Dec 05 2025 Sergey Bolshakov <sbolshakov@altlinux.org> 2025.12.0-alt1
- 2025.12.0 released

* Fri Oct 24 2025 Sergey Bolshakov <sbolshakov@altlinux.org> 2025.10.3-alt1
- 2025.10.3 relesed

* Wed Jan 15 2025 Sergey Bolshakov <sbolshakov@altlinux.org> 2025.1.2-alt2
- dropped obsolete buildreqs

* Wed Jan 15 2025 Sergey Bolshakov <sbolshakov@altlinux.org> 2025.1.2-alt1
- 2025.1.2 released

* Mon Nov 11 2024 Sergey Bolshakov <sbolshakov@altlinux.org> 2024.11.1-alt1
- 2024.11.1 released

* Fri Nov 08 2024 Sergey Bolshakov <sbolshakov@altlinux.org> 2024.11.0-alt1
- 2024.11.0 released

* Tue Sep 17 2024 Sergey Bolshakov <sbolshakov@altlinux.org> 2024.9.2-alt1
- 2024.9.2 released

* Thu Sep 05 2024 Sergey Bolshakov <sbolshakov@altlinux.org> 2024.9.0-alt1
- 2024.9.0 released

* Thu Jul 11 2024 Sergey Bolshakov <sbolshakov@altlinux.org> 2024.7.2-alt1
- 2024.7.2 released

* Mon Jul 08 2024 Sergey Bolshakov <sbolshakov@altlinux.org> 2024.7.1-alt1
- 2024.7.1 released

* Thu Jul 04 2024 Sergey Bolshakov <sbolshakov@altlinux.org> 2024.7.0-alt1
- 2024.7.0 released

* Wed May 08 2024 Sergey Bolshakov <sbolshakov@altlinux.org> 2024.5.2-alt1
- 2024.5.2 released

* Mon May 06 2024 Sergey Bolshakov <sbolshakov@altlinux.org> 2024.5.1-alt1
- 2024.5.1 released

* Fri Mar 15 2024 Sergey Bolshakov <sbolshakov@altlinux.ru> 2024.3.1-alt1
- 2024.3.1 released

* Tue Mar 12 2024 Sergey Bolshakov <sbolshakov@altlinux.ru> 2024.3.0-alt1
- 2024.3.0 released

* Wed Jan 17 2024 Sergey Bolshakov <sbolshakov@altlinux.ru> 2024.1.3-alt1
- 2024.1.3 released

* Tue Nov 07 2023 Sergey Bolshakov <sbolshakov@altlinux.ru> 2023.11.1-alt1
- 2023.11.1 released

* Fri Sep 15 2023 Sergey Bolshakov <sbolshakov@altlinux.ru> 2023.9.2-alt2
- interpackage deps fixed

* Thu Sep 14 2023 Sergey Bolshakov <sbolshakov@altlinux.ru> 2023.9.2-alt1
- 2023.9.2 released

* Mon Jul 10 2023 Sergey Bolshakov <sbolshakov@altlinux.ru> 2023.7.1-alt1
- 2023.7.1 released

* Wed May 10 2023 Sergey Bolshakov <sbolshakov@altlinux.ru> 2023.5.2-alt1
- 2023.5.2 released

* Fri Mar 10 2023 Sergey Bolshakov <sbolshakov@altlinux.ru> 2023.3.3-alt1
- 2023.3.3 released

* Mon Jan 23 2023 Sergey Bolshakov <sbolshakov@altlinux.ru> 2023.1.7-alt1
- 2023.1.7 released

* Sat Nov 12 2022 Daniel Zagaynov <kotopesutility@altlinux.org> 2022.11.2-alt1.1
- NMU: used %%add_python3_req_skip because Sisyphus does not provide debugpy.

* Wed Nov 09 2022 Sergey Bolshakov <sbolshakov@altlinux.ru> 2022.11.2-alt1
- 2022.11.2 released

* Thu Sep 15 2022 Sergey Bolshakov <sbolshakov@altlinux.ru> 2022.9.4-alt1
- 2022.9.4 released

* Wed Jul 20 2022 Sergey Bolshakov <sbolshakov@altlinux.ru> 2022.7.5-alt1
- 2022.7.5 released

* Thu Jul 14 2022 Sergey Bolshakov <sbolshakov@altlinux.ru> 2022.7.0-alt1
- 2022.7.0 released

* Thu May 19 2022 Sergey Bolshakov <sbolshakov@altlinux.ru> 2022.5.5-alt1
- 2022.5.5 released

* Tue Mar 29 2022 Sergey Bolshakov <sbolshakov@altlinux.ru> 2022.3.7-alt1
- 2022.3.7

* Thu Feb 10 2022 Sergey Bolshakov <sbolshakov@altlinux.ru> 2022.2.5-alt1
- 2022.2.5 released

* Tue Oct 12 2021 Sergey Bolshakov <sbolshakov@altlinux.ru> 2021.10.4-alt1
- 2021.10.4 released

* Thu Oct 07 2021 Sergey Bolshakov <sbolshakov@altlinux.ru> 2021.10.0-alt1
- 2021.10.0 released

* Fri Aug 06 2021 Sergey Bolshakov <sbolshakov@altlinux.ru> 2021.8.2-alt1
- 2021.8.2 released

* Mon Jun 21 2021 Sergey Bolshakov <sbolshakov@altlinux.ru> 2021.6.6-alt1
- 2021.6.6 released

* Wed Apr 21 2021 Sergey Bolshakov <sbolshakov@altlinux.ru> 2021.4.6-alt1
- 2021.4.6 released

* Tue Apr 13 2021 Sergey Bolshakov <sbolshakov@altlinux.ru> 2021.4.4-alt1
- 2021.4.4 released

* Fri Apr 09 2021 Sergey Bolshakov <sbolshakov@altlinux.ru> 2021.4.1-alt1
- 2021.4.1 released

* Tue Mar 16 2021 Sergey Bolshakov <sbolshakov@altlinux.ru> 2021.3.4-alt1
- 2021.3.4 released

* Thu Feb 25 2021 Sergey Bolshakov <sbolshakov@altlinux.ru> 2021.2.3-alt3
- get rid of deprecated zwave dependency

* Thu Feb 25 2021 Sergey Bolshakov <sbolshakov@altlinux.ru> 2021.2.3-alt2
- interdependencies corrected

* Fri Feb 19 2021 Sergey Bolshakov <sbolshakov@altlinux.ru> 2021.2.3-alt1
- 2021.2.3 released

* Fri Jan 29 2021 Sergey Bolshakov <sbolshakov@altlinux.ru> 2021.1.5-alt1
- 2021.1.5-alt1 released

* Mon Nov 23 2020 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.118.2-alt1
- 0.118.2 released

* Mon Nov 02 2020 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.117.2-alt1
- 0.117.2 released

* Fri Oct 16 2020 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.116.4-alt1
- 0.116.4 released

* Wed Sep 30 2020 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.115.6-alt1
- 0.115.6 released

* Mon Sep 21 2020 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.115.2-alt1
- 0.115.2 released

* Tue Aug 18 2020 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.114.2-alt1
- 0.114.2 released

* Tue Jul 21 2020 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.112.5-alt1
- 0.112.5 released

* Mon Jul 06 2020 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.112.1-alt1
- 0.112.1-alt1 released

* Mon May 04 2020 Stanislav Levin <slev@altlinux.org> 0.106.5-alt2
- Dropped runtime dependency on importlib_metadata.

* Wed Mar 04 2020 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.106.5-alt1
- 0.106.5 released

* Wed Feb 12 2020 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.105.3-alt1
- 0.105.3 released

* Wed Jan 22 2020 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.104.3-alt1
- 0.104.3 released

* Mon Jan 20 2020 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.104.2-alt1
- 0.104.2 released

* Fri Jan 17 2020 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.104.1-alt1
- 0.104.1 released

* Thu Jan 16 2020 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.104.0-alt1
- 0.104.0 released

* Sat Jan 11 2020 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.103.6-alt1
- 0.103.6 released

* Thu Nov 28 2019 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.102.2-alt1
- initial
